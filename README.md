# PostgreSQL & PostGIS Learning Repository

A comprehensive, hands-on guide to learning PostgreSQL and PostGIS with practical examples in Python and Go.

## 🎯 What You'll Learn

- **PostgreSQL Fundamentals**: Tables, queries, indexes, transactions, and advanced features
- **PostGIS**: Spatial database extension for geographic objects
- **Real-World Projects**: Build location-based applications
- **Two Languages**: Examples in both Python and Go

## 📚 Course Structure

### Module 1: PostgreSQL Basics
- [Lesson 1: Getting Started](./lessons/01-postgresql-basics/README.md)
  - Installation with Docker
  - Basic SQL operations (CREATE, INSERT, SELECT, UPDATE, DELETE)
  - Data types and constraints
  - Practice exercises

### Module 2: Intermediate PostgreSQL
- [Lesson 2: Advanced Queries](./lessons/02-intermediate-postgresql/README.md)
  - JOINs and relationships
  - Aggregations and GROUP BY
  - Subqueries and CTEs
  - Indexes and performance

### Module 3: PostGIS Introduction
- [Lesson 3: Spatial Databases](./lessons/03-postgis-intro/README.md)
  - Installing PostGIS
  - Geometry types (Point, LineString, Polygon)
  - Spatial queries and relationships
  - Real-world mapping examples

### Module 4: Advanced PostGIS
- [Lesson 4: Complex Spatial Operations](./lessons/04-advanced-postgis/README.md)
  - Spatial indexes (GiST)
  - Distance calculations
  - Buffer zones and intersections
  - Building a location-based service

## 🚀 Quick Start

### Prerequisites
- Docker and Docker Compose
- Python 3.8+ OR Go 1.19+
- A code editor (VS Code recommended)

### Setup

1. **Clone and navigate to repository**
```bash
cd geo
```

2. **Start PostgreSQL with PostGIS**
```bash
docker-compose up -d
```

3. **Choose your language path**

**For Python:**
```bash
cd python-examples
python -m venv venv
source venv/bin/activate  # On Windows: venv\Scripts\activate
pip install -r requirements.txt
```

**For Go:**
```bash
cd go-examples
go mod download
```

## 🐘 Database Connection Details

- **Host**: localhost
- **Port**: 5432
- **Database**: geodb
- **Username**: geouser
- **Password**: geopass

Connection string: `postgresql://geouser:geopass@localhost:5432/geodb`

## 📖 How to Use This Repository

1. Start with **Lesson 1** and work through each lesson sequentially
2. Each lesson has:
   - 📝 Theory and concepts
   - 💻 Code examples (Python AND Go)
   - 🎯 Hands-on exercises
   - ✅ Solutions
3. Run the examples and modify them to learn
4. Complete the exercises before moving to the next lesson

## 🛠️ Project Structure

```
geo/
├── README.md                          # This file
├── docker-compose.yml                 # PostgreSQL + PostGIS setup
├── lessons/                           # All lessons
│   ├── 01-postgresql-basics/
│   ├── 02-intermediate-postgresql/
│   ├── 03-postgis-intro/
│   └── 04-advanced-postgis/
├── python-examples/                   # Python code
│   ├── requirements.txt
│   ├── lesson1/
│   ├── lesson2/
│   ├── lesson3/
│   └── lesson4/
└── go-examples/                       # Go code
    ├── go.mod
    ├── lesson1/
    ├── lesson2/
    ├── lesson3/
    └── lesson4/
```

## 🎓 Learning Path

**Beginner** (Week 1-2)
- Complete Lessons 1-2
- Master basic SQL operations
- Understand database design

**Intermediate** (Week 3-4)
- Complete Lesson 3
- Learn spatial concepts
- Build simple mapping apps

**Advanced** (Week 5-6)
- Complete Lesson 4
- Build a complete location-based service
- Optimize spatial queries

## 🌟 Real-World Projects

By the end of this course, you'll build:

1. **Restaurant Finder**: Find nearby restaurants using location
2. **Route Planner**: Calculate distances and optimal routes
3. **Geofencing App**: Create virtual boundaries and track entries/exits
4. **Heatmap Generator**: Visualize spatial data density

## 📚 Additional Resources

- [PostgreSQL Official Documentation](https://www.postgresql.org/docs/)
- [PostGIS Documentation](https://postgis.net/documentation/)
- [Python psycopg2 Guide](https://www.psycopg.org/docs/)
- [Go pgx Documentation](https://github.com/jackc/pgx)

## 💡 Tips for Success

1. **Practice Daily**: Spend at least 30 minutes coding each day
2. **Experiment**: Modify examples and see what happens
3. **Use Both Languages**: Learn the concepts in one, then try the other
4. **Build Projects**: Apply what you learn to real problems
5. **Ask Questions**: Use the exercises to test your understanding

## 🐛 Troubleshooting

**Can't connect to database?**
- Ensure Docker is running: `docker-compose ps`
- Check ports: `docker-compose logs postgres`

**Import errors in Python?**
- Activate virtual environment
- Reinstall: `pip install -r requirements.txt`

**Go module issues?**
- Run: `go mod tidy`
- Ensure Go 1.19+: `go version`

## 📝 License

MIT License - Feel free to use this for learning!

## 🤝 Contributing

Found a typo or want to add examples? Feel free to improve this learning resource!

---

**Ready to start?** Head to [Lesson 1: PostgreSQL Basics](./lessons/01-postgresql-basics/README.md) and let's begin! 🚀

