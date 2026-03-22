# knowledge-Representation-Model-Checking
## Description
This demonstrates how to represent knowledge symbolically in Python and use model checking to answer logical queries. 
All reasoning comes from logic, not procedural steps.

The system is described by the following statements:

1. If the alarm is on, the building is empty. (`A => E`)
2. The building is not empty. (`¬E`)
3. If the building is empty, the security system is armed. (`E => S`)
4. The security system is not armed. (`¬S`)

### Symbols
- `A` → Alarm is on  
- `E` → Building is empty  
- `S` → Security system is armed  

---

## How It Works
- The Knowledge Base (`KB`) is represented using symbolic logical expressions (`And`, `Not`, `Implication`).  
- Model checking iterates over all possible truth assignments to verify entailment for queries.  
- Queries include checking whether the KB entails:
  - Alarm (`A`)
  - Empty (`E`)
  - Armed (`S`)
  - NOT Alarm (`¬A`)

---

## Example Output

```
Does KB entail Alarm? False
Does KB entail Empty? False
Does KB entail Armed? False
Does KB entail NOT Alarm? True
```
