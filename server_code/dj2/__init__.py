import pymysql

# Install PyMySQL as MySQLdb to maintain compatibility
pymysql.install_as_MySQLdb()

# Fix PyMySQL compatibility with Django
pymysql.version_info = (2, 1, 8, 'final', 0)
pymysql.__version__ = '2.1.8'