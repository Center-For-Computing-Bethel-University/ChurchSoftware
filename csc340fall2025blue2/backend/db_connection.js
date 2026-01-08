// Author: David Begg
// Modified by:
// Date: 10/30/2025
// Modification Date:
// Description: This file contains the logic for connecting to the database.

import mysql from 'mysql2';
import dotenv  from "dotenv"
dotenv.config({ path: './.development.env' })

export const Conn = mysql.createPool({
    connectionLimit: 10,
    host: process.env.DATABASE_ADDRESS,
    user: process.env.DATABASE_USER,
    password: process.env.DATABASE_PASSWORD,
    database: process.env.DATABASE_NAME,
    rowsAsArray: true,
})
