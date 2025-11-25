<a name="readme-top"></a>

<div align="center">

  <!-- ASCII ART LOGO -->
  <pre>
    ____                      __                  __              _     
   /  _/___ _   _____  ____  / /_____  ________  / /   ____  ____(_)____
   / // __ \ | / / _ \/ __ \/ __/ __ \/ ___/ _ \/ /   / __ \/ __  / ___/
 _/ // / / / |/ /  __/ / / / /_/ /_/ / /  /  __/ /___/ /_/ / /_/ / /__  
/___/_/ /_/|___/\___/_/ /_/\__/\____/_/   \___/_____/\____/\__, /\___/  
                                                          /____/        
      :: Relational Database & Integrity Verification System ::
  </pre>

  <h3 align="center">InventoryLogic DB</h3>

  <p align="center">
    A SQLite-based relational database management system designed to demonstrate strict data integrity and automated quality control.
    <br />
    <a href="#usage"><strong>Run QC Checks »</strong></a>
  </p>
</div>

<!-- BADGES -->
<div align="center">

[![SQLite](https://img.shields.io/badge/SQLite-Database-003B57?logo=sqlite&logoColor=white)]()
[![Python](https://img.shields.io/badge/Python-Scripting-blue?logo=python&logoColor=white)]()
[![Quality](https://img.shields.io/badge/Quality-Control_Scripts-FF9900)]()

</div>

<br />

## 📖 About The Project

**InventoryLogic DB** is a backend prototype focused on **Data Integrity**.

In database management, "Garbage In, Garbage Out" is a major risk. This project constructs a normalized Relational Database (Products linked to Suppliers) and populates it with probabilistic data. Crucially, it includes a **Quality Control (QC) Engine** that scans the database for logical errors—such as negative stock levels, free items, or orphaned records—simulating the job of a Data Analyst maintaining database health.

### 🔧 Built With
*   **Python**
*   **SQLite3** (Embedded Relational Database)
*   **OS/Random** (System Operations & Simulation)

---

## 🚀 Getting Started

### Installation

1.  **Clone the repo**
    ```sh
    git clone https://github.com/chiMsyt/InventoryLogic_DB.git
    ```
2.  **No external dependencies required** (Uses standard Python libraries).
3.  **Run the DB Manager**
    ```sh
    python db_manager.py
    ```

---

## ⚙️ How It Works

### 1. Relational Schema Construction
The script initializes a persistent local file `warehouse.db` with a **One-to-Many** relationship:
*   **Suppliers Table:** (ID, Name, Email)
*   **Products Table:** (ID, Name, Stock, Price, Supplier_ID via Foreign Key)

### 2. Probabilistic Error Injection
To demonstrate the effectiveness of the Quality Checks, the script generates 50+ products but probabilistically injects errors:
*   **5% Chance:** Item price set to $0.00.
*   **8% Chance:** Stock quantity becomes negative (e.g., -5).
*   **5% Chance:** Supplier ID set to '99' (Non-existent), creating "Orphaned Data."

### 3. The Quality Control (QC) Engine
After data entry, the system runs SQL queries to flag anomalies:
*   `🚩 FLAG: Negative stock detected`
*   `🚩 FLAG: Invalid price detected`
*   `🚩 FLAG: Orphaned data (Foreign Key Violation)`

This demonstrates the ability to not just *store* data, but *audit* it for accuracy.

---

## 👤 Contact

Project Link: [https://github.com/chiMsyt/InventoryLogic_DB](https://github.com/chiMsyt/InventoryLogic_DB)