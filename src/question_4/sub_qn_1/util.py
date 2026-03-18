import os

from pyspark.sql import SparkSession
from pyspark.sql.types import ArrayType, IntegerType, StringType, StructField, StructType


def get_spark(name):
    return SparkSession.builder.appName(name).enableHiveSupport().getOrCreate()


def _map_primitive_type(type_name):
    primitive_types = {
        "string": StringType(),
        "int": IntegerType(),
        "integer": IntegerType(),
    }
    if type_name not in primitive_types:
        raise ValueError(f"Unsupported type in schema: {type_name}")
    return primitive_types[type_name]


def build_schema(schema_config):
    schema_type = schema_config["type"].lower()

    if schema_type == "struct":
        fields = []
        for field in schema_config["fields"]:
            field_schema = build_schema(field["schema"])
            fields.append(StructField(field["name"], field_schema, field.get("nullable", True)))
        return StructType(fields)

    if schema_type == "array":
        element_type = build_schema(schema_config["elementType"])
        return ArrayType(element_type, schema_config.get("containsNull", True))

    return _map_primitive_type(schema_type)


def get_employee_schema_config():
    return {
        "type": "struct",
        "fields": [
            {"name": "id", "nullable": False, "schema": {"type": "string"}},
            {
                "name": "employeeDetails",
                "nullable": True,
                "schema": {
                    "type": "struct",
                    "fields": [
                        {"name": "firstName", "nullable": True, "schema": {"type": "string"}},
                        {"name": "lastName", "nullable": True, "schema": {"type": "string"}},
                    ],
                },
            },
            {
                "name": "contacts",
                "nullable": True,
                "schema": {
                    "type": "array",
                    "elementType": {
                        "type": "struct",
                        "fields": [
                            {"name": "contactType", "nullable": True, "schema": {"type": "string"}},
                            {"name": "contactValue", "nullable": True, "schema": {"type": "string"}},
                        ],
                    },
                },
            },
            {
                "name": "projects",
                "nullable": True,
                "schema": {
                    "type": "array",
                    "elementType": {
                        "type": "struct",
                        "fields": [
                            {"name": "projectName", "nullable": True, "schema": {"type": "string"}},
                            {
                                "name": "tasks",
                                "nullable": True,
                                "schema": {"type": "array", "elementType": {"type": "string"}},
                            },
                        ],
                    },
                },
            },
        ],
    }


def read_json_dynamic(spark, file_path):
    if not os.path.exists(file_path):
        raise FileNotFoundError(f"Input JSON file not found: {file_path}")

    schema = build_schema(get_employee_schema_config())
    return spark.read.schema(schema).json(file_path)
