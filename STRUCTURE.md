# Repository Structure

Visual guide to the repository organization.

```
geo/
│
├── 📄 README.md                          Main course overview and introduction
├── 📄 GETTING_STARTED.md                 Quick 5-minute setup guide
├── 📄 QUICK_REFERENCE.md                 SQL & PostGIS cheat sheet
├── 📄 PROJECTS.md                        10 project ideas with implementations
├── 📄 SUMMARY.md                         Complete course summary
├── 📄 STRUCTURE.md                       This file - repository navigation
├── 📄 .gitignore                         Git ignore rules
│
├── 🐳 docker-compose.yml                 PostgreSQL + PostGIS setup
│
├── 📁 init-scripts/                      Database initialization
│   └── 📄 01-init.sql                    PostGIS extension setup
│
├── 📁 lessons/                           Course lessons (theory)
│   │
│   ├── 📁 01-postgresql-basics/
│   │   └── 📄 README.md                  Lesson 1: SQL fundamentals
│   │       • Tables, schemas, data types
│   │       • CRUD operations
│   │       • Basic queries and filtering
│   │       • Indexes and constraints
│   │
│   ├── 📁 02-intermediate-postgresql/
│   │   └── 📄 README.md                  Lesson 2: Intermediate SQL
│   │       • Table relationships (foreign keys)
│   │       • JOIN operations
│   │       • Aggregations and GROUP BY
│   │       • Subqueries and CTEs
│   │       • Transactions and ACID
│   │
│   ├── 📁 03-postgis-intro/
│   │   └── 📄 README.md                  Lesson 3: Spatial databases
│   │       • PostGIS basics
│   │       • Geometry types (Point, Line, Polygon)
│   │       • Distance calculations
│   │       • Spatial queries
│   │       • Real-world mapping
│   │
│   └── 📁 04-advanced-postgis/
│       └── 📄 README.md                  Lesson 4: Advanced spatial ops
│           • Buffers and intersections
│           • Geofencing
│           • Route optimization
│           • Clustering and heatmaps
│           • Complete location service
│
├── 📁 python-examples/                   Python implementations
│   │
│   ├── 📄 README.md                      Python setup and guide
│   ├── 📄 requirements.txt               Python dependencies (psycopg2, etc.)
│   │
│   ├── 📁 lesson1/                       Lesson 1 Python code
│   │   ├── 📄 README.md                  Setup instructions
│   │   ├── 🐍 basic_crud.py              CRUD operations example
│   │   └── 🐍 advanced_queries.py        Complex queries example
│   │
│   ├── 📁 lesson2/                       Lesson 2 Python code
│   │   ├── 🐍 joins_and_relations.py     JOINs and relationships
│   │   └── 🐍 ctes_and_subqueries.py     CTEs and subqueries
│   │
│   ├── 📁 lesson3/                       Lesson 3 Python code
│   │   └── 🐍 spatial_basics.py          PostGIS basics
│   │
│   └── 📁 lesson4/                       Lesson 4 Python code
│       └── 🐍 advanced_spatial.py        Advanced PostGIS operations
│
└── 📁 go-examples/                       Go implementations
    │
    ├── 📄 README.md                      Go setup and guide
    ├── 📄 go.mod                         Go module definition
    │
    ├── 📁 lesson1/                       Lesson 1 Go code
    │   ├── 📄 README.md                  Setup instructions
    │   ├── 🔷 basic_crud.go              CRUD operations example
    │   └── 🔷 advanced_queries.go        Complex queries example
    │
    ├── 📁 lesson2/                       Lesson 2 Go code
    │   ├── 🔷 joins_and_relations.go     JOINs and relationships
    │   └── 🔷 ctes_and_subqueries.go     CTEs and subqueries
    │
    ├── 📁 lesson3/                       Lesson 3 Go code
    │   └── 🔷 spatial_basics.go          PostGIS basics
    │
    └── 📁 lesson4/                       Lesson 4 Go code
        └── 🔷 advanced_spatial.go        Advanced PostGIS operations
```

---

## 📚 How to Navigate

### 🎯 Quick Start Path

1. **Setup** → Read `GETTING_STARTED.md`
2. **Start Database** → Run `docker-compose up -d`
3. **Choose Language** → Python or Go
4. **Begin Learning** → `lessons/01-postgresql-basics/README.md`

### 📖 For Learning

**Follow this order:**
1. Read lesson theory: `lessons/XX-topic/README.md`
2. Run code examples: `python-examples/lessonX/` or `go-examples/lessonX/`
3. Complete exercises in lesson README
4. Move to next lesson

### 🔍 For Reference

- **Quick lookup** → `QUICK_REFERENCE.md`
- **Project ideas** → `PROJECTS.md`
- **Setup help** → `GETTING_STARTED.md`
- **Course overview** → `README.md`

---

## 📂 File Purposes

### Root Level Files

| File | Purpose |
|------|---------|
| `README.md` | Main course introduction, features, structure |
| `GETTING_STARTED.md` | Step-by-step setup guide (5 minutes) |
| `QUICK_REFERENCE.md` | SQL & PostGIS cheat sheet for quick lookup |
| `PROJECTS.md` | 10 project ideas with starter code |
| `SUMMARY.md` | Complete course summary and outcomes |
| `STRUCTURE.md` | This file - repository navigation |
| `docker-compose.yml` | PostgreSQL + PostGIS container setup |
| `.gitignore` | Git ignore rules for Python, Go, etc. |

### Lessons Directory

**Purpose:** Theory, concepts, and exercises for each lesson

Each lesson contains:
- Detailed explanations of concepts
- SQL examples and syntax
- Hands-on exercises with solutions
- Key takeaways and tips

### Python Examples

**Purpose:** Working Python code for all lessons

Each example includes:
- Complete, runnable code
- Comments explaining concepts
- Error handling patterns
- Best practices

**Key library:** `psycopg2` - PostgreSQL adapter for Python

### Go Examples

**Purpose:** Working Go code for all lessons

Each example includes:
- Complete, runnable code
- Comments explaining concepts
- Proper error handling
- Idiomatic Go patterns

**Key library:** `pgx/v5` - High-performance PostgreSQL driver for Go

---

## 🎓 Learning Flow

```
                Start Here
                    ↓
        [GETTING_STARTED.md]
                    ↓
        Setup Database (Docker)
                    ↓
        Choose Language (Python/Go)
                    ↓
        ┌───────────────────────┐
        │  Lesson 1: Basics     │ ← Read theory in lessons/
        │  • Tables & CRUD      │   Run code in python-examples/
        │  • Data types         │        or go-examples/
        │  • Basic queries      │
        └───────────┬───────────┘
                    ↓
        ┌───────────────────────┐
        │  Lesson 2: Inter.     │
        │  • JOINs              │
        │  • Aggregations       │
        │  • CTEs               │
        └───────────┬───────────┘
                    ↓
        ┌───────────────────────┐
        │  Lesson 3: PostGIS    │
        │  • Spatial data       │
        │  • Distances          │
        │  • Queries            │
        └───────────┬───────────┘
                    ↓
        ┌───────────────────────┐
        │  Lesson 4: Advanced   │
        │  • Geofencing         │
        │  • Clustering         │
        │  • Optimization       │
        └───────────┬───────────┘
                    ↓
        [PROJECTS.md]
                    ↓
        Build Your Own App!
```

---

## 🔧 Development Workflow

### For Students

```bash
# 1. Start database
docker-compose up -d

# 2. Navigate to your language
cd python-examples  # or go-examples

# 3. Setup environment
python -m venv venv && venv\Scripts\activate
pip install -r requirements.txt

# 4. Run examples
python lesson1/basic_crud.py

# 5. Experiment and learn!
```

### For Contributors

```bash
# 1. Fork and clone
git clone https://github.com/yourusername/geo.git

# 2. Create branch
git checkout -b feature/new-lesson

# 3. Make changes
# Add new lessons, examples, or improvements

# 4. Test everything
docker-compose up -d
# Run all examples to verify

# 5. Submit PR
git push origin feature/new-lesson
```

---

## 📊 Content Overview

### Lessons (Theory)
- **4 comprehensive lessons**
- **50+ pages of content**
- **Exercises with solutions**
- **Real-world examples**

### Code Examples
- **15+ working examples**
- **Python and Go implementations**
- **Best practices included**
- **Production-ready patterns**

### Supporting Materials
- **Setup guides**
- **Quick reference**
- **Project ideas**
- **Troubleshooting help**

---

## 🎯 File Count Summary

```
Total Files: 35+

Documentation:      8 files
Lessons:            4 files
Python Examples:    7 files
Go Examples:        7 files
Configuration:      3 files
Support Files:      6+ files
```

---

## 💡 Tips for Navigation

### Using GitHub
- Browse files easily on GitHub
- Use search to find specific topics
- Star the repo for easy access
- Fork to customize for your needs

### Using Locally
- Use VS Code for best experience
- Enable Markdown preview
- Use folder tree view
- Search across files (Ctrl+Shift+F)

### Quick Access
- Bookmark `QUICK_REFERENCE.md`
- Keep `GETTING_STARTED.md` handy
- Refer to `PROJECTS.md` for ideas
- Use `SUMMARY.md` for overview

---

## 🚀 Where to Go Next

**Just starting?**
→ `GETTING_STARTED.md`

**Need quick lookup?**
→ `QUICK_REFERENCE.md`

**Ready to learn?**
→ `lessons/01-postgresql-basics/README.md`

**Want to build?**
→ `PROJECTS.md`

**Looking for code?**
→ `python-examples/` or `go-examples/`

---

**Happy learning!** 📚🚀

