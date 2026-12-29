#!/usr/bin/env python3
"""Check the EcosystemActor schema projection against the pinned metamodel contract."""
import json
from pathlib import Path
import sys
from jsonschema import Draft7Validator

ROOT = Path(__file__).resolve().parents[1]
EXPECTED = {
 "required": ["id","type","name","version","lifecycle_status","actor_kind"],
 "type": {"const":"EcosystemActor"},
 "actor_kind": {"enum":["customer","supplier","partner","regulator","platform","competitor"]},
 "exchange_directions": {"items":{"enum":["inbound","outbound"]}},
}
def main():
 schema = json.loads((ROOT/"schemas/entity.schema.json").read_text())
 props = schema.get("properties",{})
 errors=[]
 if schema.get("metamodel_version") != "1.0.0": errors.append("metamodel_version must be 1.0.0")
 if schema.get("required") != EXPECTED["required"]: errors.append("required fields differ from metamodel contract")
 for field, expected in EXPECTED.items():
  if field == "required": continue
  actual=props.get(field,{})
  if field=="exchange_directions": actual=actual.get("items",{})
  for key,value in expected.items():
   if actual.get(key)!=value: errors.append(f"{field}.{key} differs from normative contract")
 rel = props.get("relationships",{}).get("items",{}).get("$ref")
 if rel != "relationship-instance.schema.json": errors.append("relationships must resolve to local relationship-instance schema")
 if not (ROOT/"schemas"/"relationship-instance.schema.json").is_file(): errors.append("relationship-instance schema missing")
 if errors:
  print("\n".join("FAIL: "+e for e in errors)); return 1
 Draft7Validator.check_schema(schema)
 print("OK: local schema is structurally valid and preserves normative EcosystemActor fields/enums")
 return 0
if __name__=="__main__": sys.exit(main())
