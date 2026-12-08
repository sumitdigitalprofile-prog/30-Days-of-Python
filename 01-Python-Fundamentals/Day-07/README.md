# Day 07 — Advanced OOP

- Inheritance lets a subclass reuse parent behavior.
- Method overriding redefines inherited behavior.
- `super()` delegates to the next class in the method resolution order.
- Polymorphism allows different objects to respond to the same method call differently.
- Encapsulation groups data and behavior; double-underscore attributes use name mangling, not absolute privacy.

## Employee Salary System
Employee stores salary using `__salary` and exposes it through `get_salary()`. Manager overrides `calculate_salary()` and adds 5000 using `super()`. Expected output: Rahul 30000 and Sumit 45000. Four diagnostic answers and the two missing practical lines were correct. Code reviewed logically, not executed.
