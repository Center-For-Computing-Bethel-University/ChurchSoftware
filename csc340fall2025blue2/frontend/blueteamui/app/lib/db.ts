// lib/db.ts
// Lightweight MySQL helper using `mysql2/promise` to provide a connection pool
// and a small `query` wrapper used across server-side handlers in the app.
import mysql from 'mysql2/promise';

// --- IMPORTANT: Cloud SQL Connection Configuration FOR LOCAL DEVELOPMENT ---
// This configuration is intended for local development when using the
// Cloud SQL Proxy. The proxy exposes the Cloud SQL instance on localhost:3306,
// so the app connects to the proxy rather than directly to the instance.
// For production deployments, you may use a Unix socket or other connection
// mechanisms depending on the hosting environment.

const pool = mysql.createPool({
  // Host/port point to the local proxy by default when developing locally
  host: process.env.DB_HOST || '127.0.0.1', // Proxy listens on localhost
  port: parseInt(process.env.DB_PORT || '3306'), // Default MySQL port
  user: process.env.DB_USER, // DB user supplied via env
  password: process.env.DB_PASSWORD, // DB password supplied via env
  database: process.env.DB_DATABASE, // Database name, e.g. 'mydb'
  waitForConnections: true, // queue when no connection available
  connectionLimit: 10, // maximum connections in the pool
  queueLimit: 0, // unlimited queue size
  // Note: Cloud SQL Proxy typically handles TLS, so SSL options are usually
  // unnecessary here for local proxy connections. Uncomment and configure
  // `ssl` if your environment requires it.
  // ssl: {
  //   rejectUnauthorized: false
  // }
});

// Generic helper that executes a SQL statement and returns typed rows.
// - T: the type of each row returned (user-defined by callers)
// - `sql`: SQL query string possibly containing `?` placeholders
// - `params`: optional array of values to replace placeholders
export async function query<T>(sql: string, params?: any[]): Promise<T[]> {
  try {
    // `pool.execute` returns a tuple: [rows, fields]
    const [rows] = await pool.execute(sql, params);
    // Cast to the generic type so callers get typed results
    return rows as T[];
  } catch (error) {
    // Log the detailed error server-side for debugging
    console.error('Database query error:', error);
    // Throw a generic error to avoid leaking DB internals to clients
    throw new Error('Failed to execute database query.');
  }
}
