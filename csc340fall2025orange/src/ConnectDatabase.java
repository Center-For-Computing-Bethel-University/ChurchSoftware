import java.nio.file.Paths;
import java.sql.*;

public class ConnectDatabase {
    public static void post (int day1, String month1, int year1, String first_name1, String last_name1, int amount1) {

        String database = "jdbc:sqlite:" + Paths.get(System.getProperty("user.dir").substring(2), "\\church_donations.db");
        Connection connection;
        String query = "INSERT INTO donations (day, month, year, first_name, last_name, amount) VALUES (?, ?, ?, ?, ?, ?)";

        try {
            connection = DriverManager.getConnection(database);
            System.out.println("Connected to database successfully");
            PreparedStatement stmt = connection.prepareStatement(query);

            stmt.setInt(1, day1);
            stmt.setString(2, month1);
            stmt.setInt(3, year1);
            stmt.setString(4, first_name1);
            stmt.setString(5, last_name1);
            stmt.setInt(6, amount1);

            stmt.executeUpdate();
            System.out.println("Donation has been added to the database");
        } catch (SQLException e) {e.printStackTrace();}
    }
}
