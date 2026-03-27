# HCI Compliance & UX/UI Architecture Report

## 1. Information Architecture

### Site Map
* **Dashboard**
* **Students**
  * Student List
  * Add New Student
  * Student Detail (Tabs: Profile, Attendance, Results, Fee History, Teacher Notes)
* **Attendance**
* **Marks & Results**
* **Fee Management**
  * Collect Fee
  * Ledger & History
* **Teacher Notes**
* **Reports** (Export focus)
* **Settings**

### Navigation Model
- **Left Sidebar:** Fixed width of 220px on desktop (>=1366px). Holds primary navigation vertically avoiding overcrowding. Collapses to 60px icon-only on narrower viewports.
- **States:** `active` navigation items are highlighted with a brand-primary background to indicate current context. Hover states use a lighter primary tint.
- **Badges:** Critical notifications (e.g., unpaid fees count) are embedded directly within the sidebar items to increase visibility without extra clicks.

### Card Sorting Rationale
- Grouped sequentially by the general school operational flow: Directory (Students) -> Daily Action (Attendance) -> Periodic Action (Marks/Notes) -> Financial (Fees).
- "Dashboard" functions as an operational quick-launch pad where 80% of daily activities (e.g., taking today's attendance, fast-tracking a fee receipt) can be initiated in exactly one click.

## 2. HCI Compliance Annotations
*Refer to individual HTML files for specific heuristic comments (Nielsen's 10, Fitts's Law, Cognitive Load minimizations) injected natively via standard HTML comments bound directly below the user interfaces.*
