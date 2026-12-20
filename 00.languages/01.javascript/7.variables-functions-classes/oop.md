# Object Oriented Programming (OOP)

Class syntax, constructor rules and `super` in full: [classes.md](classes.md).

> Correction: The source file does not run. `class Person` is declared twice: `SyntaxError: Identifier 'Person' has already been declared`. Run each section below separately, or rename one class.

## Class and Constructor

- A class is a blueprint for creating objects.
- The constructor runs automatically each time an object is created from the class.

```js
class Person {
    constructor(name, age) {
        this.name = name;
        this.age = age;
    }

    getPersonDetails() {
        return { name: this.name, age: this.age };
    }
}
const person = new Person("Sumit", 26);
console.log(person.getPersonDetails()); // { name: 'Sumit', age: 26 }
```

## Static Methods

Static methods belong to the class, not to its objects.

```js
class User {
    constructor(name, age) {
        this.name = name;
        this.age = age;
    }

    static countUser() {
        console.log("In count user function");
    }

    register() {
        console.log(
            "Register function called and user name is:",
            this.name,
            "and age is:",
            this.age
        );
    }
}

const bob = new User("bob", 25);
User.countUser(); // In count user function
bob.register();   // Register function called and user name is: bob and age is: 25
bob.countUser();  // TypeError: bob.countUser is not a function
```

> Correction: The source calls a static method "common for all objects". There is one copy, on the class, and objects cannot call it directly.

| | Static | Instance |
|---|---|---|
| Stored on | The class (`User`) | `User.prototype` |
| Call | `User.countUser()` | `bob.register()` |
| `this` | The class | The object |
| Use for | Helpers, factories, shared counters | Work on one object's data |

> Added: `countUser` above does not count. A static field does:

```js
class Visitor {
    static count = 0;
    constructor() {
        Visitor.count++;
    }
}
new Visitor();
new Visitor();
console.log(Visitor.count); // 2
```

## Inheritance

A child class inherits the properties and methods of its parent. This example uses `User` from above.

```js
class Member extends User { // Member: child, User: parent
    constructor(name, age, email) {
        super(name, age); // calls parent constructor
        this.email = email;
    }

    getEmail() {
        console.log(this.email);
    }
}
const mike = new Member("Mike", 35, "mike@getnada.com");
mike.getEmail();    // mike@getnada.com
mike.register();    // Register function called and user name is: Mike and age is: 35
Member.countUser(); // In count user function (static methods are inherited too)
console.log(mike instanceof User); // true
```

- **How it works:** `extends` links `Member.prototype` to `User.prototype` (instance methods) and `Member` to `User` (static methods).

## Single vs Multiple Inheritance

JavaScript supports single inheritance only: `class D extends A, B {}` is a `SyntaxError`.

> Correction: An inheritance chain is multi-level, not multiple, inheritance: each class still has one parent. To combine several sources, use mixins or composition.

> Added: Both options:

```js
// Mixin: a function that takes a class and returns an extended one
const CanSwim = (Base) => class extends Base {
    swim() { return "swimming"; }
};
const CanFly = (Base) => class extends Base {
    fly() { return "flying"; }
};
class Animal {}
class Duck extends CanSwim(CanFly(Animal)) {}
const duck = new Duck();
console.log(duck.swim(), duck.fly()); // swimming flying

// Composition: an object holds another object
class Engine {
    start() { return "engine started"; }
}
class Car {
    constructor() {
        this.engine = new Engine();
    }
    start() { return this.engine.start(); }
}
console.log(new Car().start()); // engine started
```

- **When to use:** inheritance for "is a" (a Doctor is a Person), composition for "has a" (a Car has an Engine). Prefer composition when unsure; it is less tightly coupled.

## Multi-Level Inheritance

```js
class Person {
    constructor(name, age, gender) {
        this.name = name;
        this.age = age;
        this.gender = gender;
    }

    getPersonInfo() {
        console.log("Person info is:", this);
    }
}

class Doctor extends Person { // inherits Person
    constructor(name, age, gender, specialization) {
        super(name, age, gender);
        this.specialization = specialization;
    }
}

class SpecialDoctor extends Doctor { // inherits Doctor
    constructor(name, age, gender, specialization, type) {
        super(name, age, gender, specialization);
        this.type = type;
    }

    getDoctorType() {
        console.log("Doctor type is:", this.type);
    }
}

const specialDoctor = new SpecialDoctor(
    "Sumit",
    25,
    "Male",
    "fitness and diet",
    "human"
);

specialDoctor.getDoctorType(); // Doctor type is: human
specialDoctor.getPersonInfo();
// Person info is: SpecialDoctor {
//   name: 'Sumit',
//   age: 25,
//   gender: 'Male',
//   specialization: 'fitness and diet',
//   type: 'human'
// }
```

![Prototype chain lookup for specialDoctor](prototype-chain.svg)

- **How it works:** a method is searched on the object, then up the prototype chain; the first match wins. If none is found by `null`, the value is `undefined`.

## Four Pillars of OOP

> Added: The source shows only inheritance; interviewers usually ask for all four.

| Pillar | Meaning | In JavaScript |
|---|---|---|
| Encapsulation | Keep data with its methods and hide it | `#private` fields, closures, getters |
| Abstraction | Show what it does, hide how | Simple public methods; no `abstract` keyword |
| Inheritance | Reuse a parent's code | `extends`, `super` |
| Polymorphism | Same call, different behaviour | Method overriding |

```js
class Shape {
    constructor() {
        if (new.target === Shape) throw new TypeError("Shape is abstract");
    }
    area() { throw new Error("Not implemented"); }
    describe() { return `Area is ${this.area()}`; }
}

class Square extends Shape {
    #side; // private (ES2022)
    constructor(side) {
        super();
        this.#side = side;
    }
    get side() { return this.#side; }
    area() { return this.#side ** 2; } // overrides Shape.area
}

class Rect extends Shape {
    constructor(w, h) {
        super();
        this.w = w;
        this.h = h;
    }
    area() { return this.w * this.h; }
}

for (const shape of [new Square(3), new Rect(2, 5)]) {
    console.log(shape.describe());
}
// Area is 9
// Area is 10
console.log(new Square(3).side); // 3
new Shape(); // TypeError: Shape is abstract
```

- `square.#side` outside the class is a `SyntaxError`. A `_side` name is only a convention, not private.
- **Gotcha:** no method overloading. Two methods with the same name: the last one wins, whatever the parameters.
