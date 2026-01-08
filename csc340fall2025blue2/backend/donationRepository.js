// Author: David Begg
// Modified by:
// Date: 10/30/2025
// Modification Date:
// Description: This file contains the logic for interacting with the database.

import { Conn } from './db_connection.js';

const UpdateDonation = async (donationData) => {
    return new Promise ((resolve, reject) => {
        Conn.execute(
            'UPDATE donation SET `amount` = ?, `purpose` = ?, `date` = ?, `giver_idgiver` = ? WHERE `iddonation` = ?',
            donationData,
            (err, rows) => {
            if (err) reject(err);
            resolve(rows);
        })
    });
}

const AddDonation = async (donationData) => {
    return new Promise ((resolve, reject) => {
        Conn.execute(
            'INSERT INTO donation (`amount`, `purpose`, `date`, `giver_idgiver`) VALUES (?, ?, ?, ?)',
            donationData,
            (err, rows) => {
            if (err) reject(err);
            resolve(rows);
        })
    });
}

const DeleteDonation = async (donationId) => {
    return new Promise ((resolve, reject) => {
        Conn.execute('DELETE FROM donation where `iddonation` = ?',
            donationId,
            (err, rows) => {
            if (err) reject(err);
            resolve(rows);
        })
    });
}

const GetDonations = async () => {
    return new Promise ((resolve, reject) => {
        Conn.query(`SELECT * FROM donation`, (err, rows) => {
            if (err) reject(err);
            resolve(rows);
        })
    });
}

export default {
    AddDonation,
    UpdateDonation,
    DeleteDonation,
    GetDonations
}