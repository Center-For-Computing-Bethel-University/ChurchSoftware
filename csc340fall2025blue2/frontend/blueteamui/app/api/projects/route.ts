// app/api/projects/route.ts
// Simple API endpoint that returns the list of project names used to
// populate the Destination dropdown in the donation UI.

import { NextResponse } from 'next/server';
import { query } from '../../lib/db';

export async function GET() {
  try {
    // Query only the project names (UI only needs the name)
    let sql;
    sql = "SELECT name FROM project";

    let data;
    data = await query(sql);

    return NextResponse.json(data, { status: 200 });
  } catch (error) {
    console.error("Project API Error:", error);

    let message;
    message = "Failed to load projects.";

    let errorText;
    errorText = (error as Error).message;

    return NextResponse.json(
      { message: message, error: errorText },
      { status: 500 }
    );
  }
}
