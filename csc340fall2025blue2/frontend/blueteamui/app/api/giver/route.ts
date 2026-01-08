// app/api/giver/route.ts
// API endpoints to lookup or create a giver (donor) record.
// - GET: accepts `?name=` and returns an existing giver if found
// - POST: creates a new giver from a JSON body

import { NextResponse } from "next/server";
import { query } from "../../lib/db";

/* ----------------------------------------------------
  GET — find giver by name
  Expects: /api/giver?name=Some+Name
  Returns: giver row if found, or empty object
---------------------------------------------------- */
export async function GET(request: Request) {
  try {
    let url;
    url = new URL(request.url);

    let name;
    name = url.searchParams.get("name");

    if (!name) {
      return NextResponse.json(
        { message: "Missing giver name in query string." },
        { status: 400 }
      );
    }

    let sql;
    sql = "SELECT * FROM giver WHERE name = ?";

    let rows;
    rows = await query(sql, [name]);

    if (rows.length > 0) {
      // Return the first matching giver
      return NextResponse.json(rows[0], { status: 200 });
    }

    // Giver not found — return an empty object (client will create one)
    return NextResponse.json({}, { status: 200 });
  } catch (error) {
    console.error("Giver GET Error:", error);

    let errorText;
    errorText = (error as Error).message;

    return NextResponse.json(
      { message: "Failed to fetch giver.", error: errorText },
      { status: 500 }
    );
  }
}

/* ----------------------------------------------------
   POST — create new giver
   Expected JSON body:
   {
     "id": number,
     "name": string,
     "type": "I" | "O"
   }
---------------------------------------------------- */
export async function POST(request: Request) {
  try {
    let body;
    body = await request.json();

    let id;
    id = body.id;

    let name;
    name = body.name;

    let type;
    type = body.type;

    if (!id || !name || !type) {
      return NextResponse.json(
        { message: "Missing required fields: id, name, type" },
        { status: 400 }
      );
    }

    let sql;
    sql = "INSERT INTO giver (idgiver, name, type) VALUES (?, ?, ?)";

    let result;
    result = await query(sql, [id, name, type]);

    return NextResponse.json(
      { message: "Giver added successfully", idgiver: id },
      { status: 201 }
    );
  } catch (error) {
    console.error("Giver POST Error:", error);

    let errorText;
    errorText = (error as Error).message;

    return NextResponse.json(
      { message: "Failed to add giver.", error: errorText },
      { status: 500 }
    );
  }
}
