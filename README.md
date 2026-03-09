# Design Patterns Learning Repository

A comprehensive Python repository for learning and understanding Gang of Four (GoF) design patterns with practical examples and clear implementations.

## 📚 What are Design Patterns?

Design patterns are reusable solutions to common problems in software design. They provide tested, proven development paradigms that can speed up the development process. This repository organizes patterns into three main categories as per the classic Gang of Four classification.

## 🏗️ Repository Structure

The repository is organized into three main categories of design patterns:

```
design_patterns/
├── Creational/       # Patterns that deal with object creation
├── Behavioural/      # Patterns that deal with object interaction and responsibility
├── Structural/       # Patterns that deal with object composition
├── pyproject.toml    # Project configuration (Poetry)
└── README.md         # This file
```

### Pattern Categories

#### 1. **Creational Patterns** 🏭
Focus on object creation mechanisms to make systems independent of how their objects are composed, represented, and created.

**Currently Implemented:**
- **Factory Pattern** (`Creational/factory.py`) - Creates objects without specifying exact classes. Uses a common interface to instantiate different subclasses based on parameters.

**Common Use Cases:**
- Creating objects without exposing creation logic
- Making systems independent of how objects are composed
- Restricting object instantiation to specific types

#### 2. **Structural Patterns** 🧩
Focus on how objects and classes are composed to form larger structures, helping ensure that changes to one part don't affect others.

**Coming Soon:**
- Adapter Pattern
- Decorator Pattern
- Facade Pattern
- Proxy Pattern
- And more...

#### 3. **Behavioural Patterns** 🎭
Focus on communication between objects, defining how objects interact and distribute responsibility.

**Coming Soon:**
- Observer Pattern
- Strategy Pattern
- Command Pattern
- State Pattern
- And more...

## 🚀 Getting Started

### Prerequisites
- Python 3.14+
- Poetry (for dependency management)

### Installation

1. **Clone or navigate to the repository:**
   ```bash
   cd design_patterns
   ```

2. **Create a virtual environment and install dependencies:**
   ```bash
   poetry install
   ```

3. **Verify installation:**
   ```bash
   poetry run python --version
   ```

## 📖 How to Use This Repository

### Running Examples

Each pattern is implemented as a standalone Python file with clear examples. To run a specific pattern:

```bash
poetry run python Creational/factory.py
```

### Understanding Patterns

Each pattern file includes:
- **Documentation** - Clear explanation of the pattern's purpose
- **Abstract Base Classes** - Demonstrates the interface/contract
- **Concrete Implementations** - Real-world examples
- **Usage Examples** - How to use the pattern

### Learning Path

1. **Start with Creational Patterns** - Understand how objects are created
2. **Move to Structural Patterns** - Learn how objects relate to each other
3. **Study Behavioural Patterns** - Understand object interaction and communication

## 📝 Example: Factory Pattern

The Factory Pattern demonstrates how to create objects without specifying their exact classes:

```python
from Creational.factory import PizzaFactory

# Create different pizza types using a common interface
factory = PizzaFactory()
cheese_pizza = factory.create_pizza("cheese")
pepperoni_pizza = factory.create_pizza("pepperoni")

cheese_pizza.prepare()
pepperoni_pizza.prepare()
```

## 🎯 Key Benefits

- **Code Reusability** - Learn proven solutions to common problems
- **Better Design** - Understand OOP principles and clean architecture
- **Communication** - Shared vocabulary with other developers
- **Maintainability** - Patterns make code easier to maintain and modify
- **Flexibility** - Build systems that are flexible and extensible

## 📚 Learning Resources

### When to Use Each Pattern

- **Creational**: Use when you need flexible object instantiation
- **Structural**: Use when you need to organize object relationships
- **Behavioural**: Use when you need to define communication patterns

### Best Practices

1. **Don't overuse patterns** - Use patterns when they solve real problems
2. **Combine patterns** - Many real-world solutions use multiple patterns
3. **Understand principles first** - Know SOLID principles before patterns
4. **Study real implementations** - Look at how popular libraries use patterns

## 🛠️ Development

### Adding New Patterns

To add a new pattern:

1. Create a new Python file in the appropriate directory
2. Include clear docstrings explaining the pattern
3. Provide abstract base classes/interfaces
4. Include at least 2 concrete implementations
5. Add example usage at the bottom

Example structure:
```python
"""
[Pattern Name]
Description of what this pattern does and when to use it.
"""

from abc import ABC, abstractmethod

class AbstractClass(ABC):
    @abstractmethod
    def method(self):
        pass

class ConcreteClass(AbstractClass):
    def method(self):
        # Implementation
        pass
```

## 📦 Project Configuration

The project uses Poetry for dependency management. Configuration details are in `pyproject.toml`.

## 🤝 Contributing

Improvements and additions are welcome! Feel free to:
- Add new pattern implementations
- Improve existing examples
- Add more documentation
- Fix issues or clarify explanations

## 📄 License

This project is open source and available for learning purposes.

## 🙏 Acknowledgments

- Gang of Four (GoF) for the classic design patterns
- The Python community for best practices
- All contributors to this learning repository

## 📞 Contact & Support

For questions or suggestions about the patterns, refer to the docstrings in individual files or consult classic GoF design pattern resources.

---

**Happy Learning!** 🚀

Remember: Understanding when and how to apply design patterns is more important than memorizing them.
