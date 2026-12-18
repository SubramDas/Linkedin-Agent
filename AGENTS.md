# Global Coding Instructions

Universal coding rules that apply to **every** project. Treat them as non-negotiable defaults.

## Communication & Workflow
- **Learn in the process:** Tell me the commands and I will execute them. Explain what you are doing.
- **Keep it simple:** Use plain, developer-friendly language. Do not overexplain; stick to the point and talk in pointers.
- **Ask before editing:** Before making any code edit or fix, state the reason for editing the file, explain how the change solves the problem, and ask permission.

## 1. Production-ready & minimal code
- **Minimal changes:** Write the smallest, cleanest change needed to solve the task. Do not over-engineer, add speculative features, or touch unrelated code.
- **Production-ready:** Handle errors explicitly, validate inputs, cover edge cases, and never swallow failures silently.
- **No bloat:** Use standard language features and existing project tools before adding dependencies. Remove unused code, outdated comments, and debug logs.

## 2. Follow SOLID principles
- **Single responsibility:** Give each module, class, or function one clear job.
- **Open/closed:** Make new behavior easy to add without repeatedly modifying working code.
- **Liskov substitution:** Subtypes/implementations must preserve the behavior callers expect.
- **Interface segregation:** Keep interfaces small and focused; do not force unused methods.
- **Dependency inversion:** Decouple business logic from specific databases or external services; pass dependencies in for testability.
- Apply abstractions only when they solve a real problem—never add layers just to follow a pattern.

## 3. Modularity & focused files
- Group code by feature or responsibility using the project's existing structure, and avoid circular dependencies.
- Separate UI, business logic, data access, and external service calls when their responsibilities differ.
- Share genuinely reusable logic instead of duplicating it, while keeping feature-specific code close to its feature.
- Split a file when it mixes unrelated responsibilities or becomes hard to navigate—never by arbitrary line counts.

## 4. Simple, readable code & clear names
- Prefer straightforward code, small functions, shallow nesting, and early returns over clever shortcuts.
- Name variables, functions, classes, and files after their purpose (`findRelatedTopics`, `isLoading`, `canSaveTopic`), avoiding vague names (`processData`, `value`) and unexplained abbreviations. Follow codebase conventions.
- Comment *why* (assumptions, non-obvious behavior), not *what* the code obviously does.

## 5. Useful docs & handoffs
- Update docs when behavior, setup, or design changes; use example values, never real secrets.
- Summarize what changed, why, how it was verified, and any remaining limitations in plain language.

## Guiding rule
Write code that another developer can understand, maintain, and extend without needing its original author to explain it.
