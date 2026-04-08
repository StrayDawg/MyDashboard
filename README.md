# Django Task Execution Dashboard

A Django-based web dashboard for viewing task execution details from:

- Microsoft SQL Server (MSSQL)
- Task log files (plain text or JSON lines)

## Features

- Reads recent task execution rows from an MSSQL table/view.
- Parses and displays recent log events from log files.
- Summary cards for total, succeeded, failed, and running tasks.
- Syncfusion Essential JS 2 Grid for task execution list (sorting/filtering/paging).
- Syncfusion Essential JS 2 Chart for duration trend.
- Syncfusion Essential JS 2 ListView for recent log events.
- Graceful handling of database connection/query errors.

## Project Layout

- `mydashboard/` Django project settings and routing.
- `dashboard/` app containing models, services, views, templates.
- `static/dashboard/styles.css` dashboard styling.

## 1) Create Virtual Environment and Install Dependencies

```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
pip install -r requirements.txt
```

Install Node dependencies for frontend asset bundling:

```powershell
npm install
```

## 2) Configure Environment Variables

Copy `.env.example` to `.env`, then update values:

- `USE_MSSQL=true`
- `MSSQL_*` connection values
- `TASK_EXECUTION_TABLE` to your real table/view name
- `LOG_DIRECTORY` to your log folder
- `SYNCFUSION_LICENSE_KEY` if your organization requires licensed key registration

## Syncfusion Essential Edition

This project uses Syncfusion EJ2 controls from npm and bundles files into Django static assets.

- Source package: `@syncfusion/ej2`
- Bundled output folder: `static/vendor/syncfusion/`
- Bundled file: `material3.css`
- Bundled file: `ej2.min.js`

Bundle Syncfusion assets after installing npm dependencies:

```powershell
npm run bundle:syncfusion
```

If you have a license key, set it in `.env`:

```env
SYNCFUSION_LICENSE_KEY=your_syncfusion_license_key
```

The app registers the key automatically in the dashboard page.

For strict enterprise deployments, this removes runtime dependency on public CDNs.

## 3) Verify MSSQL ODBC Driver

Install Microsoft ODBC Driver 18 for SQL Server if not already present.

## 4) Run the App

```powershell
npm run bundle:syncfusion
python manage.py runserver
```

Open:

- <http://127.0.0.1:8000/>

## Database Schema

The dashboard uses a hybrid approach:

- **TaskType** (Django-managed) - Task categories
- **TaskDetail** (Django-managed) - Detailed task metadata linked to TaskType
- **TaskExecution** (MSSQL unmanaged) - Execution records read from external MSSQL table

### TaskType (Managed by Django)

Represents a task category or type.

| Column      | Type              | Description                   |
| ----------- | ----------------- | ----------------------------- |
| id          | BigAutoField      | Primary key                   |
| name        | CharField(255)    | Unique task type name         |
| description | TextField         | Optional description          |
| created_at  | DateTimeField     | Auto-set on creation          |
| updated_at  | DateTimeField     | Auto-updated on changes       |

Default types seeded by migrations: DataSync, Reporting, Maintenance, ETL, Backup.

### TaskDetail (Managed by Django)

Detailed metadata about a task, linked to a task type.

| Column      | Type              | Description                                       |
| ----------- | ----------------- | ------------------------------------------------- |
| id          | BigAutoField      | Primary key                                       |
| task_name   | CharField(255)    | Name of the task                                  |
| description | TextField         | Optional description                              |
| task_type   | ForeignKey        | Link to task type (PROTECT)                       |
| is_active   | BooleanField      | Active flag (default: True)                       |
| created_at  | DateTimeField     | Auto-set on creation                              |
| updated_at  | DateTimeField     | Auto-updated on changes                           |

Unique constraint: `(task_name, task_type)` - prevents duplicate task names per type.

### TaskExecution (Unmanaged - Reads from MSSQL)

Execution records read from existing MSSQL table. Optional FK link to TaskDetail for Django-managed tasks.

Expected MSSQL table columns:

| Column            | Type             | Description                           |
| ----------------- | ---------------- | ------------------------------------- |
| task_name         | VARCHAR          | Name of the executed task             |
| status            | VARCHAR          | Execution status                      |
| started_at        | DATETIME         | Execution start time                  |
| finished_at       | DATETIME         | Execution end time (nullable)         |
| duration_seconds  | FLOAT            | Duration in seconds (nullable)        |
| details           | TEXT             | Additional details (nullable)         |

Optional Django field (not in MSSQL unless manually added):

- task_detail_id: FK link to TaskDetail for associating executions with Django-managed tasks.

## Expected MSSQL Columns

The model expects these columns on `TASK_EXECUTION_TABLE`:

- `task_name`
- `status`
- `started_at`
- `finished_at` (nullable)
- `duration_seconds` (nullable)
- `details` (nullable)

If your schema differs, edit `dashboard/models.py` fields to match your table.

## Log Parsing

The dashboard scans files from:

- `LOG_DIRECTORY`
- matching `LOG_FILE_GLOB` (fallback: `*.jsonl`)

Supported line formats:

1. JSON line:
   - `{ "timestamp": "...", "level": "INFO", "message": "..." }`
2. Space-delimited:
   - `2026-04-08T10:15:30 INFO Job started`
3. Fallback:
   - Entire line as message

## Optional: Django Admin

If you want admin access for local testing:

```powershell
python manage.py migrate
python manage.py createsuperuser
```

Note: `TaskExecution` is unmanaged (`managed=False`), so Django will not create/alter that table.

## Troubleshooting

- DB error on homepage:
  - validate `.env` values and SQL Server network access.
- No logs displayed:
  - verify `LOG_DIRECTORY` path and `LOG_FILE_GLOB` pattern.
- ODBC issues:
  - confirm `MSSQL_DRIVER` matches installed driver name.
- Syncfusion static files missing:
   run `npm install` and `npm run bundle:syncfusion` before starting the server.
