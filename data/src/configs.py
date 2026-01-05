import os

jdbc_hostname = os.getenv("DB_HOST")
jdbc_port = os.getenv("DB_PORT", "5432")
jdbc_database = os.getenv("DB_NAME")
jdbc_username = os.getenv("DB_USER")
jdbc_password = os.getenv("DB_PASSWORD")
driver_path = os.getenv("SPARK_DRIVER_PATH")

jdbc_url = f"jdbc:postgresql://{jdbc_hostname}:{jdbc_port}/{jdbc_database}"