import java.sql.Connection;
import java.sql.DriverManager;
import java.sql.SQLException;
import java.sql.Statement;

public class DatabaseConnection {
    // Use a RELATIVE path so it works on any machine (place the .db next to your .jar / run folder)
    private static final String DB_URL = "jdbc:sqlite:church_donations.db";

    public static Connection connect() throws SQLException {
        return DriverManager.getConnection(DB_URL);
    }

    // Optional: first run will create tables if they don't exist
    public static void initSchema() throws SQLException {
        String ddl =
                "PRAGMA foreign_keys = ON; " +
                        "CREATE TABLE IF NOT EXISTS donors (" +
                        " id INTEGER PRIMARY KEY, first_name TEXT NOT NULL, last_name TEXT NOT NULL);" +
                        "CREATE TABLE IF NOT EXISTS donations (" +
                        " id INTEGER PRIMARY KEY," +
                        " day INTEGER NOT NULL CHECK(day BETWEEN 1 AND 31)," +
                        " month TEXT NOT NULL," +
                        " year INTEGER NOT NULL CHECK(year BETWEEN 1900 AND 2100)," +
                        " first_name TEXT NOT NULL," +
                        " last_name  TEXT NOT NULL," +
                        " dept1 TEXT, dept2 TEXT, dept3 TEXT," +
                        " amount NUMERIC NOT NULL CHECK(amount >= 0)," +
                        " donor_id INTEGER," +
                        " is_cash INTEGER NOT NULL DEFAULT 0 CHECK(is_cash IN (0,1))," +
                        " check_num TEXT," +
                        " created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP," +
                        " FOREIGN KEY (donor_id) REFERENCES donors(id) ON UPDATE CASCADE ON DELETE SET NULL);" +
                        "CREATE INDEX IF NOT EXISTS idx_donations_date ON donations(year, month, day);" +
                        "CREATE INDEX IF NOT EXISTS idx_donations_name ON donations(last_name, first_name);" +
                        "CREATE INDEX IF NOT EXISTS idx_donations_donor ON donations(donor_id);";
        try (Connection c = connect(); Statement s = c.createStatement()) {
            s.executeUpdate(ddl);
        }
    }
}
