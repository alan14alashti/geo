# Getting Started with PostgreSQL & PostGIS

Follow this guide to get up and running in minutes!

## 🚀 Quick Start (5 minutes)

### Step 1: Start the Database

```bash
# Make sure Docker is running, then:
docker-compose up -d

# Verify it's running:
docker-compose ps
```

You should see the `geo-postgres` container running.

### Step 2: Choose Your Language

#### Option A: Python

```bash
cd python-examples

# Create virtual environment
python -m venv venv

# Activate it
# Windows:
venv\Scripts\activate
# macOS/Linux:
source venv/bin/activate

# Install dependencies
pip install -r requirements.txt

# Run first example
python lesson1/basic_crud.py
```

#### Option B: Go

```bash
cd go-examples

# Download dependencies
go mod download

# Run first example
cd lesson1
go run basic_crud.go
```

### Step 3: Start Learning!

Open [lessons/01-postgresql-basics/README.md](lessons/01-postgresql-basics/README.md) and follow along!

---

## 🔍 Verify Installation

### Check Database Connection

**Using psql (PostgreSQL command line):**

```bash
docker exec -it geo-postgres psql -U geouser -d geodb

# Inside psql:
SELECT PostGIS_Version();
\dt  # List tables
\q   # Quit
```

**Using Python:**

```python
import psycopg2

conn = psycopg2.connect(
    host="localhost",
    port=5432,
    database="geodb",
    user="geouser",
    password="geopass"
)
print("Connected successfully!")
conn.close()
```

**Using Go:**

```go
package main

import (
    "context"
    "fmt"
    "github.com/jackc/pgx/v5"
)

func main() {
    conn, _ := pgx.Connect(context.Background(), 
        "postgres://geouser:geopass@localhost:5432/geodb")
    defer conn.Close(context.Background())
    fmt.Println("Connected successfully!")
}
```

---

## 📚 Learning Path

### Week 1-2: PostgreSQL Fundamentals
- **Lesson 1**: Basic CRUD operations
- **Lesson 2**: JOINs, CTEs, and aggregations
- ⏱️ Time: 10-15 hours
- 🎯 Goal: Master SQL basics

### Week 3-4: Spatial Databases
- **Lesson 3**: PostGIS introduction
- **Lesson 4**: Advanced spatial operations
- ⏱️ Time: 10-15 hours
- 🎯 Goal: Build location-based features

### Project Week
- Build your own location-based application
- Ideas: Restaurant finder, delivery service, route planner
- ⏱️ Time: 10-20 hours
- 🎯 Goal: Real-world experience

---

## 🛠️ Database Tools

### pgAdmin (Web Interface)

```bash
# Start pgAdmin (optional)
docker-compose --profile tools up -d pgadmin

# Open browser to: http://localhost:5050
# Email: admin@geo.local
# Password: admin
```

Add server connection:
- Host: postgres (or host.docker.internal on Mac/Windows)
- Port: 5432
- Database: geodb
- Username: geouser
- Password: geopass

### DBeaver (Desktop Application)

1. Download from [dbeaver.io](https://dbeaver.io/)
2. Install and open
3. Create new PostgreSQL connection
4. Use connection details from above

---

## 📖 Course Structure

```
Lesson 1: PostgreSQL Basics (2-3 hours)
├── Tables and schemas
├── CRUD operations
├── Data types
└── Basic queries

Lesson 2: Intermediate PostgreSQL (3-4 hours)
├── Table relationships
├── JOINs
├── Aggregations
├── Subqueries and CTEs
└── Transactions

Lesson 3: PostGIS Introduction (3-4 hours)
├── Spatial data types
├── Points, lines, polygons
├── Distance calculations
└── Spatial queries

Lesson 4: Advanced PostGIS (4-5 hours)
├── Geofencing
├── Buffer zones
├── Clustering
├── Route optimization
└── Complete location service
```

---

## 💡 Study Tips

1. **Code Along**: Don't just read, type the examples yourself
2. **Experiment**: Modify examples and see what happens
3. **Do Exercises**: Complete all exercises before moving on
4. **Build Projects**: Apply knowledge immediately
5. **Use Both Languages**: Reinforce concepts by trying both Python and Go

---

## 🐛 Common Issues

### Issue: Can't connect to database

**Solution:**
```bash
# Check if container is running
docker-compose ps

# Check logs
docker-compose logs postgres

# Restart
docker-compose restart postgres
```

### Issue: Port 5432 already in use

**Solution:**
```bash
# Stop other PostgreSQL instances
# Or change port in docker-compose.yml:
ports:
  - "5433:5432"  # Use 5433 instead
```

### Issue: Python import errors

**Solution:**
```bash
# Make sure virtual environment is activated
# Windows:
venv\Scripts\activate
# macOS/Linux:
source venv/bin/activate

# Reinstall packages
pip install -r requirements.txt
```

### Issue: Go module errors

**Solution:**
```bash
go mod tidy
go mod download
```

---

## 🎯 Next Steps

1. ✅ Complete this setup
2. 📖 Start with [Lesson 1](lessons/01-postgresql-basics/README.md)
3. 💻 Run the code examples
4. ✍️ Complete the exercises
5. 🚀 Build your own project

---

## 📞 Need Help?

- Check the lesson READMEs for detailed explanations
- Look at code examples in `python-examples/` and `go-examples/`
- Review PostgreSQL docs: https://www.postgresql.org/docs/
- Review PostGIS docs: https://postgis.net/documentation/

---

**Ready to start?** Head to [Lesson 1: PostgreSQL Basics](lessons/01-postgresql-basics/README.md)! 🚀

