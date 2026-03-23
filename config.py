import os

BASE_DIR = os.path.dirname(os.path.abspath(__file__))

DATABASE_PATH = os.path.join(BASE_DIR, "database", "metadata.db")

DATA_FOLDER = os.path.join(BASE_DIR, "data")

OUTPUT_FOLDER = os.path.join(BASE_DIR, "output")