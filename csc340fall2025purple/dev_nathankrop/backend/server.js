import express from "express";
import cors from "cors";
import { Pool } from "pg";

const app = express();

// Enable CORS for all routes
app.use(cors());

// Parse JSON bodies
app.use(express.json());

const pool = new Pool({
  connectionString: process.env.DATABASE_URL
});

// Root check
app.get("/", (req, res) => {
  res.json({ message: "Backend is running" });
});

// Handle donations
app.post("/api/submit", async (req, res) => {
  const { name, donate, where_to, instructions } = req.body;
  try {
    await pool.query(
      "INSERT INTO donations (name, amount, placement, instructions) VALUES ($1, $2, $3, $4)",
      [name, donate, where_to, instructions]
    );
    res.json({ message: "Saved successfully" });
  } catch (err) {
    console.error("DB error:", err);
    res.status(500).json({ message: "Database error" });
  }
});

