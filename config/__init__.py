# Use PyMySQL as the MySQL driver so the project runs without compiling
# the mysqlclient C extension. Django expects the MySQLdb module name.
try:
    import pymysql

    pymysql.install_as_MySQLdb()
except ImportError:
    # PyMySQL is only needed when DB_ENGINE=mysql; SQLite works without it.
    pass
