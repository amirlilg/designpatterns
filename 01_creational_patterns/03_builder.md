# Two examples for use-cases for the Builder pattern.

## 1. SQL Query Builders (Database ORMs) 🗃️

In many applications, you need to construct database queries. These queries can become very complex with many optional parts like `WHERE` clauses, `ORDER BY`, `GROUP BY`, and `LIMIT`.

The Complex Object (Product): The final, executable SQL query string (e.g., `"SELECT name, email FROM users WHERE age > 30 ORDER BY name ASC;"`).

The Builder's Role: Instead of manually concatenating strings, which is messy and error-prone, developers use a Query Builder object. This builder provides a series of clean, chainable methods.

The Building Process: A developer builds the query step-by-step. They might start with `queryBuilder.select("name", "email")`, then conditionally add `.where("age > 30")` if a filter is active, and finally add `.orderBy("name")`. Each method call adds a part to the internal query representation without the developer having to worry about correct SQL syntax or clause order. When done, they call a final method like .getSQL() to retrieve the complete, well-formed query string.

This pattern is used heavily in Object-Relational Mappers (ORMs) like SQLAlchemy (Python), Doctrine (PHP), and TypeORM (TypeScript).

## 2. HTTP Request Builders (API Clients) 🌐

When your application needs to communicate with a web server or a third-party API, it must create an HTTP request. A request object can have many components: a URL, an HTTP method (GET, POST, etc.), multiple headers, query parameters, and an optional request body.

The Complex Object (Product): The final HTTP Request object, ready to be sent over the network.

The Builder's Role: Libraries for making HTTP calls provide a Request Builder. This avoids forcing the developer to use a massive constructor with a dozen optional parameters.

The Building Process: The developer uses the builder to configure the request in pieces. For example: `requestBuilder.url("https://api.example.com/data")`, then `.method("POST")`, followed by adding headers like `.header("Authorization", "Bearer ...")` and `.header("Content-Type", "application/json")`, and finally setting the `.body("{'key':'value'}")`. Once all parts are configured, calling `.build`() returns the immutable, ready-to-send Request object.

This approach is central to popular libraries like OkHttp (Java/Kotlin) and is the conceptual basis for how libraries like Requests (Python) are used.