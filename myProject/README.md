# Cultural Double Standards API

## Problem
Societies often judge the same behavior differently for men and women (e.g., ambition = "leader" for men, "aggressive" for women). Most examples go unrecorded, making it hard to recognize and challenge cultural bias.

## Endpoints

### POST /double-standards
Submit a new double standard example.

**Request Body Example:**
```json
{
  "behavior": "ambitious at work",
  "male_label": "leader",
  "female_label": "aggressive",
  "context": "workplace",
  "date": "2025-08-20"
}
