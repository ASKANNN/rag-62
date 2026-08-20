DOCUMENTS = [
    {
        "title": "Python asyncio",
        "category": "python",
        "content": (
            "Python's asyncio library coordinates coroutines using an "
            "event loop. Tasks can yield control while waiting for I/O, "
            "allowing other tasks to run without blocking the program."
        ),
    },
    {
        "title": "Python Generators",
        "category": "python",
        "content": (
            "Generators in Python produce a sequence of values lazily "
            "using the yield keyword, which saves memory compared to "
            "building an entire list in memory at once."
        ),
    },
    {
        "title": "Python Decorators",
        "category": "python",
        "content": (
            "Decorators wrap a function to extend its behavior without "
            "modifying its source code, commonly used for logging, "
            "caching, and access control."
        ),
    },
    {
        "title": "Python Virtual Environments",
        "category": "python",
        "content": (
            "Virtual environments isolate project dependencies so that "
            "packages installed for one Python project do not conflict "
            "with packages required by another project."
        ),
    },
    {
        "title": "JavaScript Event Loop",
        "category": "javascript",
        "content": (
            "JavaScript uses an event loop to coordinate asynchronous "
            "operations and execute queued callbacks after the current "
            "call stack has finished running."
        ),
    },
    {
        "title": "JavaScript Promises",
        "category": "javascript",
        "content": (
            "Promises represent the eventual result of an asynchronous "
            "operation in JavaScript and can be chained using then and "
            "catch to handle success or failure."
        ),
    },
    {
        "title": "TypeScript",
        "category": "javascript",
        "content": (
            "TypeScript adds static typing on top of JavaScript, helping "
            "developers catch type-related errors during development "
            "instead of at runtime."
        ),
    },
    {
        "title": "FastAPI",
        "category": "web",
        "content": (
            "FastAPI is a Python framework for building web APIs. It "
            "supports asynchronous request handlers using async and "
            "await and automatically generates OpenAPI documentation."
        ),
    },
    {
        "title": "Django",
        "category": "web",
        "content": (
            "Django is a full-featured Python web framework that "
            "includes an ORM, authentication system, and admin panel "
            "out of the box, following a batteries-included philosophy."
        ),
    },
    {
        "title": "REST API",
        "category": "web",
        "content": (
            "REST APIs expose resources through HTTP endpoints and "
            "commonly use methods such as GET, POST, PUT, PATCH, and "
            "DELETE to manipulate resource state."
        ),
    },
    {
        "title": "GraphQL",
        "category": "web",
        "content": (
            "GraphQL lets clients request exactly the fields they need "
            "in a single query, avoiding the over-fetching and "
            "under-fetching problems common with REST endpoints."
        ),
    },
    {
        "title": "gRPC",
        "category": "web",
        "content": (
            "gRPC is a high-performance remote procedure call framework "
            "that uses Protocol Buffers for serialization and supports "
            "streaming between services over HTTP/2."
        ),
    },
    {
        "title": "WebSockets",
        "category": "web",
        "content": (
            "WebSockets provide a persistent, full-duplex connection "
            "between client and server, enabling real-time updates "
            "without repeated HTTP polling."
        ),
    },
    {
        "title": "PostgreSQL Transactions",
        "category": "database",
        "content": (
            "PostgreSQL transactions group multiple database operations "
            "into a single atomic unit of work, ensuring that either all "
            "changes are applied or none are."
        ),
    },
    {
        "title": "PostgreSQL Indexes",
        "category": "database",
        "content": (
            "Database indexes can improve query performance by allowing "
            "PostgreSQL to find rows without scanning the entire table, "
            "at the cost of extra storage and slower writes."
        ),
    },
    {
        "title": "SQL Joins",
        "category": "database",
        "content": (
            "SQL joins combine rows from two or more tables based on a "
            "related column, with inner, left, right, and full outer "
            "joins each returning a different set of matched rows."
        ),
    },
    {
        "title": "Database Normalization",
        "category": "database",
        "content": (
            "Normalization organizes relational tables to reduce data "
            "redundancy and improve data integrity by splitting data "
            "into related tables connected by foreign keys."
        ),
    },
    {
        "title": "MongoDB",
        "category": "database",
        "content": (
            "MongoDB stores information as flexible document-like "
            "records rather than rows in traditional relational tables, "
            "making it well suited for unstructured data."
        ),
    },
    {
        "title": "Redis Caching",
        "category": "database",
        "content": (
            "Redis is an in-memory key-value store often used as a "
            "cache to reduce load on a primary database and speed up "
            "frequently repeated read operations."
        ),
    },
    {
        "title": "Elasticsearch",
        "category": "database",
        "content": (
            "Elasticsearch is a distributed search engine built for "
            "fast full-text search and analytics over large volumes of "
            "structured and unstructured data."
        ),
    },
    {
        "title": "Vector Databases",
        "category": "database",
        "content": (
            "Vector databases store numerical embeddings and support "
            "similarity search, enabling applications like semantic "
            "search and recommendation systems."
        ),
    },
    {
        "title": "React",
        "category": "frontend",
        "content": (
            "React applications are built from components. Components "
            "can manage state and re-render user interfaces "
            "automatically whenever their underlying data changes."
        ),
    },
    {
        "title": "Vue.js",
        "category": "frontend",
        "content": (
            "Vue.js is a progressive JavaScript framework for building "
            "user interfaces, offering a reactive data-binding system "
            "and a gentle learning curve."
        ),
    },
    {
        "title": "Redux Toolkit",
        "category": "frontend",
        "content": (
            "Redux Toolkit provides utilities for managing shared "
            "application state in JavaScript applications, reducing the "
            "boilerplate needed by plain Redux."
        ),
    },
    {
        "title": "CSS Flexbox",
        "category": "frontend",
        "content": (
            "Flexbox is a CSS layout model that arranges items in a "
            "single row or column, making it easier to align and "
            "distribute space among elements in a container."
        ),
    },
    {
        "title": "HTML Semantics",
        "category": "frontend",
        "content": (
            "Semantic HTML elements such as header, nav, and article "
            "describe the meaning of content to browsers and assistive "
            "technologies, improving accessibility and SEO."
        ),
    },
    {
        "title": "Docker",
        "category": "devops",
        "content": (
            "Docker packages applications and their dependencies into "
            "containers that can run consistently across different "
            "environments, from a developer laptop to production."
        ),
    },
    {
        "title": "Docker Compose",
        "category": "devops",
        "content": (
            "Docker Compose defines and runs multi-container "
            "applications using a single YAML file, simplifying local "
            "development environments with multiple services."
        ),
    },
    {
        "title": "Kubernetes",
        "category": "devops",
        "content": (
            "Kubernetes orchestrates containerized applications across "
            "a cluster of machines, automatically handling scaling, "
            "scheduling, and recovery from failures."
        ),
    },
    {
        "title": "CI/CD Pipelines",
        "category": "devops",
        "content": (
            "Continuous integration and continuous delivery pipelines "
            "automatically build, test, and deploy code changes, "
            "helping teams ship software more frequently and reliably."
        ),
    },
    {
        "title": "Terraform",
        "category": "devops",
        "content": (
            "Terraform lets teams define cloud infrastructure as code, "
            "so servers, networks, and other resources can be created "
            "and updated in a repeatable, version-controlled way."
        ),
    },
    {
        "title": "Load Balancing",
        "category": "devops",
        "content": (
            "Load balancers distribute incoming network traffic across "
            "multiple servers, improving availability and preventing "
            "any single server from becoming overwhelmed."
        ),
    },
    {
        "title": "Microservices",
        "category": "architecture",
        "content": (
            "A microservices architecture splits an application into "
            "small, independently deployable services that communicate "
            "over the network, as opposed to a single monolithic codebase."
        ),
    },
    {
        "title": "Message Queues",
        "category": "architecture",
        "content": (
            "Message queues such as RabbitMQ and Kafka let services "
            "communicate asynchronously by publishing and consuming "
            "messages, decoupling producers from consumers."
        ),
    },
    {
        "title": "OAuth2 Authentication",
        "category": "security",
        "content": (
            "OAuth2 is an authorization framework that lets applications "
            "obtain limited access to a user's resources on another "
            "service without exposing the user's password."
        ),
    },
    {
        "title": "JWT Tokens",
        "category": "security",
        "content": (
            "JSON Web Tokens encode claims about a user in a signed "
            "token that a server can verify without needing to look up "
            "session state in a database on every request."
        ),
    },
    {
        "title": "Linux File Permissions",
        "category": "devops",
        "content": (
            "Linux uses read, write, and execute permissions for the "
            "owner, group, and others of a file, controlling who can "
            "access or modify it."
        ),
    },
    {
        "title": "Bash Scripting",
        "category": "devops",
        "content": (
            "Bash scripts automate repetitive command-line tasks by "
            "chaining shell commands together into a single executable "
            "file with variables, loops, and conditionals."
        ),
    },
    {
        "title": "Unit Testing with pytest",
        "category": "testing",
        "content": (
            "pytest is a Python testing framework that discovers test "
            "functions automatically and provides fixtures for setting "
            "up and tearing down test dependencies."
        ),
    },
    {
        "title": "Neural Networks",
        "category": "ml",
        "content": (
            "Neural networks consist of layers of interconnected nodes "
            "that learn to map inputs to outputs by adjusting weights "
            "during training to minimize prediction error."
        ),
    },
    {
        "title": "Embeddings",
        "category": "ml",
        "content": (
            "Embeddings are dense numerical vectors that represent the "
            "meaning of text, images, or other data so that similar "
            "items end up close together in vector space."
        ),
    },
]
