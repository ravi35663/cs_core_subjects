# Classes

Related: [functions.md](functions.md#constructor-function) (constructor functions, how `new` works), [oop.md](oop.md) (static methods, inheritance types, OOP pillars).

ES6 classes are syntactic sugar over JavaScript's prototype-based inheritance: a cleaner, more readable way to create objects and handle inheritance.

## Before ES6: Constructor Function + Prototype

```js
function Bike(model, color) {
    this.model = model;
    this.color = color;
}
Bike.prototype.getInfo = function () {
    return this.model + " bike has " + this.color + " color";
};

const bike = new Bike();
console.log(bike.getInfo()); // undefined bike has undefined color
console.log(new Bike("Yamaha", "blue").getInfo()); // Yamaha bike has blue color
```

> Correction: The source calls `new Bike()` without arguments, so both properties are `undefined`. It also never prints the result.

## ES6 Class Syntax

The same behaviour, easier to read and maintain.

```js
class Bike2 {
    constructor(model, color) {
        this.model = model;
        this.color = color;
    }
    getInfo() {
        return this.model + " bike has " + this.color + " color";
    }
}

const bike2 = new Bike2("Yamaha", "blue");
console.log(bike2.getInfo());                  // Yamaha bike has blue color
console.log(typeof Bike2);                     // function
console.log(Object.hasOwn(bike2, "getInfo"));  // false
console.log(bike2.getInfo === Bike2.prototype.getInfo); // true
```

- **How it works:** `getInfo` is stored once on `Bike2.prototype`. `bike2.getInfo` is not on the object, so JavaScript finds it through the prototype.

> Correction: "Syntactic sugar" is only mostly true. Classes also behave differently and add features such as `#private` fields:

| | Constructor function | Class |
|---|---|---|
| Call without `new` | Allowed | `TypeError: Class constructor Bike2 cannot be invoked without 'new'` |
| Use before its line | Works (hoisted) | `ReferenceError` ([TDZ](variables-scope-hoisting.md#temporal-dead-zone-tdz)) |
| Strict mode | Only if enabled | Always inside the class body |
| Prototype methods in `for...in` | Listed | Not listed (non-enumerable) |

> Added: Interview gotcha: a method taken off its object loses `this`.

```js
const { getInfo } = bike2;
getInfo(); // TypeError: Cannot read properties of undefined (reading 'model')
```

Fix: `bike2.getInfo.bind(bike2)`, or an arrow function class field (one copy per object).

## Constructor Method

A special method that runs automatically when an object is created with `new`. It initializes the object's properties.

```js
class Employee {
    constructor(name) {
        this.name = name;
    }
}
const emp = new Employee("Ravi");
console.log("Name is ", emp.name); // Name is  Ravi
```

> Correction: The source comment says `// Ravi`; the line prints `Name is  Ravi` (two spaces: one in the string, one from `console.log`).

If no constructor is defined, JavaScript provides a default one:

| Class | Default constructor |
|---|---|
| Base | `constructor() {}` |
| Child (`extends`) | `constructor(...args) { super(...args); }` |

### Only one constructor

Defining more than one is a `SyntaxError`, so nothing in the file runs.

```js
class Employee {
    constructor() {
        this.name = "John";
    }
    constructor() { // SyntaxError: A class may only have one constructor
        this.age = 30;
    }
}
```

> Added: Use default parameters or static factory methods instead.

```js
class Employee {
    constructor(name = "John", age = 30) {
        this.name = name;
        this.age = age;
    }
    static fromJSON(json) {
        const { name, age } = JSON.parse(json);
        return new Employee(name, age);
    }
}
console.log(new Employee()); // Employee { name: 'John', age: 30 }
console.log(Employee.fromJSON('{"name":"Ravi","age":28}')); // Employee { name: 'Ravi', age: 28 }
```

## Calling the Parent Constructor (super)

`super(...)` calls the parent's constructor. It must run before `this` is used in the child constructor.

```js
class Person {
    constructor(name, age) {
        this.name = name;
        this.age = age;
    }
}

class Student extends Person {
    constructor(name, age, roll_no) {
        super(name, age); // call parent constructor
        this.roll_no = roll_no;
    }
}

const student = new Student("Sunny", 20, 1);
console.log(student.age, student.name, student.roll_no); // 20 Sunny 1
```

- **How it works:** in a child class, the parent constructor creates the object, so `this` does not exist until `super()` returns.
- **Gotcha:** a child constructor without `super()` throws on `new`, even if it never uses `this`: `ReferenceError: Must call super constructor in derived class before accessing 'this' or returning from derived constructor`.
- `super()` in a class without `extends` is a `SyntaxError`.
- `super.method()` calls the parent's version of a method. More on inheritance: [oop.md](oop.md#inheritance).
