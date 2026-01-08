// app/api/gcp/route.ts
// API route to GET recent donations and POST new donation records.
// This file runs server-side in Next.js app router and uses the shared DB helper.

import { NextResponse } from 'next/server';
import { query } from '../../lib/db';

interface DonationRecord {
  id: number;
  donor_name: string;
  amount: number;
  donation_date: string;
  item_donated?: string;
  notes?: string;
}

export async function GET() {
  try {
    let sql;
    sql =
      'SELECT donation.iddonation, giver.name, donation.amount, donation.date, donation.purpose FROM donation JOIN giver ON donation.giver_idgiver = giver.idgiver WHERE donation.date >= DATE_SUB(CURDATE(), INTERVAL 7 DAY);';

    let data;
    data = await query<DonationRecord>(sql);

    return NextResponse.json(data, { status: 200 });
  } catch (error) {
    console.error('API Route Error:', error);
    return NextResponse.json(
      { message: 'Failed to retrieve donations from the database.', error: (error as Error).message },
      { status: 500 }
    );
  }
}

function convertToMySQLDate(usDate: string) {
  // Input: MM/DD/YYYY
  let parts;
  parts = usDate.split("/");

  let month;
  month = parts[0];

  let day;
  day = parts[1];

  let year;
  year = parts[2];

  return `${year}-${month}-${day}`;
}


export async function POST(request: Request) {
  try {
    function convertToMySQLDate(usDate: string) {
      let parts;
      parts = usDate.split("/");

      let month;
      month = parts[0];

      let day;
      day = parts[1];

      let year;
      year = parts[2];

      return `${year}-${month}-${day}`;
    }

    let body;
    body = await request.json();

    let giver_id;
    giver_id = body.giver_id;

    let amount;
    amount = body.amount;

    let date;
    date = body.date;

    let purpose;
    purpose = body.purpose;

    // Random donation ID
    let donationId;
    donationId = Math.floor(Math.random() * 100000000);

    // Convert UI date → MySQL format
    let mysqlDate;
    mysqlDate = convertToMySQLDate(date);

    // Validate
    if (!giver_id || !amount || !date || !purpose) {
      return NextResponse.json(
        { message: "Missing required fields: giver_id, amount, date, purpose" },
        { status: 400 }
      );
    }

    let sql;
    sql =
      "INSERT INTO donation (iddonation, giver_idgiver, amount, date, purpose) VALUES (?, ?, ?, ?, ?)";

    let result;
    result = await query(sql, [
      donationId,
      giver_id,
      amount,
      mysqlDate,
      purpose
    ]);

    return NextResponse.json(
      {
        message: "Donation added successfully",
        donation_id: donationId
      },
      { status: 201 }
    );
  } catch (error) {
    console.error("POST Error:", error);

    let msg;
    msg = (error as Error).message;

    return NextResponse.json(
      { message: "Failed to add donation.", error: msg },
      { status: 500 }
    );
  }
}

