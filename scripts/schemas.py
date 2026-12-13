from atomroute.core import save
from atomroute.frontend import Circuit
from atomroute.hardware import Hardware, zoned
from atomroute.metrics import Cost
from atomroute.physical import Report, Schedule

for cls in (Hardware, Circuit, Schedule, Report, Cost):
    save("architectures/schemas/" + cls.__name__.lower() + ".schema.json", cls.model_json_schema())
zoned(4, 2, 2).write("architectures/synthetic/zoned.json")
Cost().write("examples/cost.json")
