# Database, Hosting & Cost Optimization

## 1. Storage Selection
- **Relational (PostgreSQL, MySQL, SQLite, MariaDB, SQL Server):** Best for structured relations, ACID transactions, reporting, and accounting.
- **NoSQL (Firestore, RTDB, MongoDB, DynamoDB):** Best for flexible documents, real-time sync, and hierarchical feeds.
- **Local Storage (Room, SQLite, Hive/Isar, CoreData, IndexedDB):** Use for offline-first state; never store sensitive secrets in browser `localStorage`.
- Always specify entities, keys, indexes, constraints, pagination, backups, migrations, retention, and deletion rules.

## 2. Hosting & Cost Comparison
| Technology | Best Use Case | Advantages | Limitations | Cost Model |
| :--- | :--- | :--- | :--- | :--- |
| Firebase | Rapid mobile/web apps | Integrated Auth, Firestore, Functions | Usage-based costs, vendor lock-in | Pay-as-you-go (Blaze) |
| Supabase | SQL-first apps | PostgreSQL + RLS + Auth | Service-specific limits | Plan + usage |
| MongoDB Atlas | Document-oriented apps | Flexible schema | Index/query planning | Plan + usage |
| Self-hosted VPS | Custom backend control | Predictable server pricing | Ops & security maintenance | Server + ops |

> **Firebase Blaze Notice:** Firebase Blaze is a pay-as-you-go plan—never claim it has a single fixed all-inclusive charge. Verify current pricing on official pricing pages (`https://firebase.google.com/pricing`, `https://supabase.com/pricing`) before quoting numbers.

Provide 4 options when recommending: (1) Best overall, (2) Lowest practical cost, (3) Best scalable, (4) High-control alternative. Avoid premature Kubernetes/microservices.
