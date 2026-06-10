#!/usr/bin/env node
/**
 * Drawio MCP Server
 * Provides tools for generating drawio diagram files for thesis use.
 */

import { Server } from "@modelcontextprotocol/sdk/server/index.js";
import { StdioServerTransport } from "@modelcontextprotocol/sdk/server/stdio.js";
import {
  ListToolsRequestSchema,
  CallToolRequestSchema
} from "@modelcontextprotocol/sdk/types.js";
import { spawn } from "child_process";
import fs from "fs";
import path from "path";

// --- Tool definitions ---

const TOOL_GENERATE_DRAWIO = {
  name: "generate_drawio",
  description: "Generate a .drawio diagram file from a structured description of shapes and connectors",
  inputSchema: {
    type: "object",
    properties: {
      outputPath: {
        type: "string",
        description: "Absolute path for the output .drawio file"
      },
      diagramName: {
        type: "string",
        description: "Name of the diagram"
      },
      shapes: {
        type: "array",
        description: "Array of shapes to add to the diagram",
        items: {
          type: "object",
          properties: {
            id: { type: "string", description: "Unique ID for this shape" },
            type: {
              type: "string",
              enum: ["box", "roundedBox", "diamond", "cylinder", "entity"],
              description: "Shape type"
            },
            label: { type: "string", description: "Display label/text" },
            x: { type: "number", description: "X position" },
            y: { type: "number", description: "Y position" },
            w: { type: "number", description: "Width" },
            h: { type: "number", description: "Height" },
            fillColor: { type: "string", description: "Fill color hex" },
            strokeColor: { type: "string", description: "Stroke color hex" },
            fontSize: { type: "number", description: "Font size" },
            bold: { type: "boolean", description: "Bold text" }
          },
          required: ["id", "type", "label", "x", "y", "w", "h"]
        }
      },
      connectors: {
        type: "array",
        description: "Array of connectors/edges between shapes",
        items: {
          type: "object",
          properties: {
            id: { type: "string", description: "Unique ID" },
            label: { type: "string", description: "Label on the connector" },
            source: { type: "string", description: "Source shape ID" },
            target: { type: "string", description: "Target shape ID" },
            waypoints: {
              type: "array",
              description: "Intermediate routing points [[x,y], ...]",
              items: {
                type: "array",
                items: { type: "number" },
                minItems: 2,
                maxItems: 2
              }
            }
          },
          required: ["id", "source", "target"]
        }
      },
      pageWidth: { type: "number", description: "Page width" },
      pageHeight: { type: "number", description: "Page height" }
    },
    required: ["outputPath", "diagramName", "shapes"]
  }
};

const TOOL_OPEN_DRAWIO = {
  name: "open_drawio",
  description: "Open a .drawio file in the drawio desktop application",
  inputSchema: {
    type: "object",
    properties: {
      filePath: {
        type: "string",
        description: "Absolute path to the .drawio file"
      }
    },
    required: ["filePath"]
  }
};

// --- Shape style generators ---

function getShapeXML(shape) {
  const {
    id, type, label, x, y, w, h,
    fillColor, strokeColor, fontSize = 11, bold = false
  } = shape;

  const fontStyle = bold ? "1" : "0";

  let style;
  switch (type) {
    case "roundedBox":
    case "entity":
      style = "rounded=1;whiteSpace=wrap;html=1;arcSize=10;"
        + "fillColor=" + (fillColor || "#D5E8F0") + ";"
        + "strokeColor=" + (strokeColor || "#1A73E8") + ";"
        + "fontSize=" + fontSize + ";fontStyle=" + fontStyle + ";"
        + "align=center;verticalAlign=middle;";
      break;
    case "diamond":
      style = "shape=rhombus;whiteSpace=wrap;html=1;"
        + "fillColor=" + (fillColor || "#E8F0FE") + ";"
        + "strokeColor=" + (strokeColor || "#1A73E8") + ";"
        + "fontSize=" + fontSize + ";fontStyle=" + fontStyle + ";"
        + "align=center;verticalAlign=middle;";
      break;
    case "cylinder":
      style = "shape=cylinder3;whiteSpace=wrap;html=1;"
        + "fillColor=" + (fillColor || "#FFF2CC") + ";"
        + "strokeColor=" + (strokeColor || "#D6B656") + ";"
        + "fontSize=" + fontSize + ";fontStyle=" + fontStyle + ";";
      break;
    default: // box
      style = "whiteSpace=wrap;html=1;"
        + "fillColor=" + (fillColor || "#FFFFFF") + ";"
        + "strokeColor=" + (strokeColor || "#000000") + ";"
        + "fontSize=" + fontSize + ";fontStyle=" + fontStyle + ";";
      break;
  }

  const escapedLabel = label
    .replace(/&/g, "&amp;")
    .replace(/</g, "&lt;")
    .replace(/>/g, "&gt;")
    .replace(/"/g, "&quot;")
    .replace(/\n/g, "&#xa;");

  return '<mxCell id="' + id + '" value="' + escapedLabel + '" style="' + style + '" parent="1" vertex="1">\n          <mxGeometry x="' + x + '" y="' + y + '" width="' + w + '" height="' + h + '" as="geometry" />\n        </mxCell>';
}

function getConnectorXML(conn) {
  const { id, label, source, target, waypoints } = conn;
  const style = "edgeStyle=orthogonalEdgeStyle;rounded=0;orthogonalLoop=1;jettySize=auto;html=1;fontSize=10;strokeColor=#000000;";

  const escapedLabel = label
    ? label.replace(/&/g, "&amp;").replace(/</g, "&lt;").replace(/>/g, "&gt;").replace(/"/g, "&quot;").replace(/\n/g, "&#xa;")
    : "";

  let geo = '<mxGeometry relative="1" as="geometry"';
  if (waypoints && waypoints.length > 0) {
    geo += ">\n            <Array as=\"points\">";
    for (const p of waypoints) {
      geo += "\n              <mxPoint x=\"" + p[0] + "\" y=\"" + p[1] + "\"/>";
    }
    geo += "\n            </Array>\n          </mxGeometry>";
  } else {
    geo += " />";
  }

  return '<mxCell id="' + id + '" value="' + escapedLabel + '" style="' + style + '" parent="1" source="' + source + '" target="' + target + '" edge="1">\n          ' + geo + '\n        </mxCell>';
}

// --- Diagram generator ---

function generateDrawioXML(diagramName, shapes, connectors, pageWidth, pageHeight) {
  const pw = pageWidth || 800;
  const ph = pageHeight || 600;

  const allCells = [];
  for (const s of shapes) {
    allCells.push("        " + getShapeXML(s));
  }
  if (connectors) {
    for (const c of connectors) {
      allCells.push("        " + getConnectorXML(c));
    }
  }

  const cellsXml = allCells.join("\n");

  return '<?xml version="1.0" encoding="UTF-8"?>\n<mxfile host="Claude" version="21.0.0">\n  <diagram name="' + diagramName + '" id="' + diagramName + '">\n    <mxGraphModel dx="800" dy="600" grid="1" gridSize="10" guides="1" tooltips="1" connect="1" arrows="1" fold="1" page="1" pageScale="1" pageWidth="' + pw + '" pageHeight="' + ph + '" math="0" shadow="0">\n      <root>\n        <mxCell id="0" />\n        <mxCell id="1" parent="0" />\n' + cellsXml + '\n      </root>\n    </mxGraphModel>\n  </diagram>\n</mxfile>';
}

// --- Server setup ---

const server = new Server(
  { name: "drawio-mcp-server", version: "1.0.0" },
  { capabilities: { tools: {} } }
);

server.setRequestHandler(ListToolsRequestSchema, async () => ({
  tools: [TOOL_GENERATE_DRAWIO, TOOL_OPEN_DRAWIO]
}));

server.setRequestHandler(CallToolRequestSchema, async (request) => {
  const { name, arguments: args } = request.params;

  try {
    if (name === "generate_drawio") {
      const { outputPath, diagramName, shapes, connectors, pageWidth, pageHeight } = args;

      const absPath = path.resolve(outputPath);
      const dir = path.dirname(absPath);
      if (!fs.existsSync(dir)) {
        fs.mkdirSync(dir, { recursive: true });
      }

      const xml = generateDrawioXML(diagramName, shapes, connectors, pageWidth, pageHeight);
      fs.writeFileSync(absPath, xml, "utf-8");

      return {
        content: [{ type: "text", text: "OK: " + absPath + " (" + shapes.length + " shapes" + (connectors ? ", " + connectors.length + " connectors" : "") + ")" }]
      };
    }

    if (name === "open_drawio") {
      const { filePath } = args;
      const absPath = path.resolve(filePath);

      if (!fs.existsSync(absPath)) {
        return {
          isError: true,
          content: [{ type: "text", text: "File not found: " + absPath }]
        };
      }

      const drawioCandidates = [
        "H:/drawio/draw.io/draw.io.exe",
        "C:/Program Files/draw.io/draw.io.exe",
        "C:/Program Files (x86)/draw.io/draw.io.exe"
      ];

      let drawioExe = null;
      for (const exe of drawioCandidates) {
        if (fs.existsSync(exe)) {
          drawioExe = exe;
          break;
        }
      }

      if (!drawioExe) {
        return {
          isError: true,
          content: [{ type: "text", text: "drawio executable not found" }]
        };
      }

      spawn(drawioExe, [absPath], { detached: true, stdio: "ignore" }).unref();

      return {
        content: [{ type: "text", text: "Opened " + absPath + " in drawio" }]
      };
    }

    return {
      isError: true,
      content: [{ type: "text", text: "Unknown tool: " + name }]
    };
  } catch (err) {
    return {
      isError: true,
      content: [{ type: "text", text: "Error: " + err.message }]
    };
  }
});

// --- Start ---

async function main() {
  const transport = new StdioServerTransport();
  await server.connect(transport);
}

main().catch((err) => {
  console.error(err);
  process.exit(1);
});
