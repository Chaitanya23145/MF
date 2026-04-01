import re

def parse_schema(file_path):
    with open(file_path, "r") as f:
        sql = f.read()

    tables = {}

    # Match CREATE TABLE blocks
    table_matches = re.findall(r'CREATE TABLE (\w+)\s*\((.*?)\);', sql, re.S | re.I)

    for table_name, columns_block in table_matches:
        columns = []

        lines = columns_block.split(",")

        for line in lines:
            line = line.strip()

            if not line or line.upper().startswith(("PRIMARY", "FOREIGN", "UNIQUE")):
                continue

            parts = line.split()
            if len(parts) >= 2:
                column_name = parts[0]
                columns.append(column_name)

        tables[table_name] = columns

    return tables