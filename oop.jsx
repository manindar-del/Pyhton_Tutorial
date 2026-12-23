# **Four Pillars of OOP in React Functional Components**

React functional components achieve OOP-like concepts using **Hooks, closures, props, reusable functions and component composition**, rather than traditional classes.

| OOP concept   | Meaning                             | React implementation  |
| ------------- | ----------------------------------- | --------------------- |
| Encapsulation | Protect internal data               | `useState`, closures  |
| Abstraction   | Hide implementation details         | Custom Hooks          |
| Inheritance   | Reuse functionality                 | Component composition |
| Polymorphism  | Same interface, different behaviour | Props and callbacks   |



## **2. Abstraction**

**Abstraction means hiding complex internal logic and exposing only the necessary functionality.**

### **Example using an API custom Hook**

**useUsers.js**

```
import { useState, useEffect } from "react";

export default function useUsers() {
    const [users, setUsers] = useState([]);
    const [loading, setLoading] = useState(true);

    useEffect(() => {
        fetch("https://jsonplaceholder.typicode.com/users")
            .then(res => {
                if (!res.ok) throw new Error("API failed");
                return res.json();
            })
            .then(data => setUsers(data))
            .catch(error => console.error(error))
            .finally(() => setLoading(false));
    }, []);

    return { users, loading };
}
```

**App.jsx**

```
import useUsers from "./useUsers";

export default function App() {
    const { users, loading } = useUsers();

    return (
        <>
            {loading
                ? "Loading..."
                : users.map(user => (
                    <p key={user.id}>{user.name}</p>
                ))
            }
        </>
    );
}
```

**App Component**\
`useUsers()`

**Custom Hook**

API calling

State management

Loading management

Error handling

`return { users, loading }`

The `App` component does not need to know how the API is called. It simply consumes the result.

This is abstraction.

## **3. Inheritance (Component Composition)**

**Inheritance means reusing existing functionality.**

React functional components prefer **component composition instead of class-based inheritance**.

### **Create a reusable parent component**

```
function Animal({ name, children }) {
    return (
        <div>
            <h2>{name}</h2>
            {children}
        </div>
    );
}
```

### **Reuse the component**

```
function Tiger() {
    return (
        <Animal name="Tiger">
            <p>Speak loudly</p>
        </Animal>
    );
}

function Cat() {
    return (
        <Animal name="Cat">
            <p>Speak smoothly</p>
        </Animal>
    );
}

export default function App() {
    return (
        <>
            <Tiger />
            <Cat />
        </>
    );
}
```

**Output:**

# **Tiger**

Speak loudly

# **Cat**

Speak smoothly

Both `Tiger` and `Cat` reuse the `Animal` component.

This achieves code reusability through composition, although it is not actual inheritance.


## **1. Encapsulation**

**Encapsulation means keeping internal data private and providing controlled access to it.**

### **Example using a custom Hook**

```
import { useState } from "react";

function useCounter() {
    const [count, setCount] = useState(0);

    const increment = () => {
        setCount(prev => prev + 1);
    };

    return { count, increment };
}

export default function App() {
    const { count, increment } = useCounter();

    return (
        <>
            <h2>{count}</h2>
            <button onClick={increment}>Increment</button>
        </>
    );
}
```

Internal counter state

## **0**

IncrementReset demo

Here:

- `count` and `setCount` are managed inside the custom Hook.
- `setCount` is not directly exposed to the component.
- The component updates the counter through `increment()`.

This is encapsulation.






## **4. Polymorphism**

**Polymorphism means the same interface performs different operations depending on the implementation.**

In React, we can achieve similar behaviour using props and callback functions.

### **Create a reusable Button component**

```
function CustomButton({ label, onClick }) {
    return (
        <button onClick={onClick}>
            {label}
        </button>
    );
}
```

### **Use the same component with different functionality**

```
export default function App() {
    const handleSubmit = () => {
        console.log("Claim Submitted");
    };

    const handleSendToBupa = () => {
        console.log("Claim Sent to Bupa");
    };

    return (
        <>
            <CustomButton
                label="Submit"
                onClick={handleSubmit}
            />

            <CustomButton
                label="Send To Bupa"
                onClick={handleSendToBupa}
            />
        </>
    );
}
```

SubmitSend To Bupa

Console output

Click a button...

Demonstration using simulated claim actions.

Both buttons use the same `CustomButton` component, but they perform different operations.

This demonstrates polymorphic behaviour.

## **5. Difference between Encapsulation and Abstraction**

| Encapsulation                 | Abstraction                              |
| ----------------------------- | ---------------------------------------- |
| Protect internal state        | Hide internal complexity                 |
| Controls how data is modified | Simplifies how functionality is used     |
| Example: hiding `setCount`    | Example: hiding API calling logic        |
| Uses state and closures       | Uses custom Hooks and reusable functions |

## **6. Real-world examples from your Bupa project**

| OOP concept   | React project example                                      |
| ------------- | ---------------------------------------------------------- |
| Encapsulation | Manage `claimSubmitting` internally inside a custom Hook   |
| Abstraction   | Hide member search API logic inside `useMemberSearch()`    |
| Composition   | Reuse Dialog, Table, Select and Button components          |
| Polymorphism  | Reuse buttons for Submit, Approve, Reject and Send to Bupa |

## **7. Interview answer**

**How do you implement OOP concepts in React functional components?**

React functional components achieve encapsulation using internal state and closures, abstraction using custom Hooks, and polymorphic behaviour using props and callback functions. For code reusability, React prefers component composition instead of traditional class-based inheritance.

**Remember in simple words:**

- **Encapsulation** → Protect data.
- **Abstraction** → Hide complexity.
- **Inheritance alternative** → Reuse components.
- **Polymorphism** → Same component, different behaviour.