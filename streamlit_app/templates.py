TEMPLATES = {
    "java": {
        "context": """
You are a senior Java developer tasked with creating a Java program that adheres to professional standards.
""",
        "standard": """
1. Follow the **Google Java Style Guide** for formatting, naming, indentation, braces, and whitespace.
2. Ensure code is highly readable and self-documenting: use meaningful names and add inline comments only where necessary.
3. Follow the DRY principle: avoid repeating logic; extract reusable code into methods or lambda expressions.
4. Use Java functional programming constructs (lambdas and streams) where applicable.
5. Keep each function/method ≤10 lines of code (excluding comments and braces); refactor logic into smaller functions if needed.
6. Write unit tests using JUnit 5: cover positive and negative test cases; use meaningful test names; keep tests focused and isolated.
""",
        "output_format": """
- First, provide the complete Java source code for the main program.
- Then, provide the complete unit test class.
- Do not include any explanations or commentary—just clean, compilable code.
"""
    },
    "react": {
        "context": """
You are a senior React developer tasked with building a React application that adheres to professional standards.
""",
        "standard": """
1. Use modern React (function components + hooks) and follow the official React style guidelines.
2. Ensure code is highly readable and self-documenting: meaningful names, minimal but helpful comments.
3. Apply the DRY principle: extract reusable logic into hooks and utility functions; create reusable components.
4. Prefer composition over inheritance; keep components pure and small (≤10 logical lines in render/effect bodies).
5. Type your code (TypeScript preferred) or provide PropTypes where TypeScript is not used.
6. Include unit tests using Jest + React Testing Library covering positive and negative cases with focused tests.
""",
        "output_format": """
- First, provide the complete React component(s) and any supporting code.
- Then, provide the complete unit test(s).
- Do not include explanations—only runnable code.
"""
    }
}
