/*****************************************************************************
 * Author:        Lizzie Williams
 * Modifier(s):   Lizzie Williams
 * Project:       Church donation system
 * Component:     Data retrival user interface
 * Purpose:       Allow the user to retrieve donations from the database
 ****************************************************************************/
"use client";

import Image from 'next/image';
import Link from "next/link";
import { useState, useEffect } from "react";
import { useRouter } from 'next/navigation';

// Define the interface for the data structure you expect from your API route
interface DonationRecord {
  iddonation: number;
  name: string;
  amount: number;
  date: string;
  purpose: string;
}

export default function Retrieval() {
    // Component state
    // - `donations`: array of donations fetched from the API
    // - `loading`: whether the fetch is in progress
    // - `error`: any error message encountered while fetching
    const [donations, setDonations] = useState<DonationRecord[]>([]);
    const [loading, setLoading] = useState(true);
    const [error, setError] = useState<string | null>(null);

    useEffect(() => {
        async function fetchDonations() {
            try {
                // CALL THE NEW APP ROUTER API PATH
                const response = await fetch('/api/gcp');
                if (!response.ok) {
                    const errorData = await response.json();
                    throw new Error(errorData.message || `HTTP error! status: ${response.status}`);
                }
                const result: DonationRecord[] = await response.json();
                setDonations(result);
            } catch (e: any) {
                console.error("Failed to fetch donations:", e);
                setError(e.message);
            } finally {
                setLoading(false);
            }
        }

        fetchDonations();
    }, []);

    if (loading) {
        return (
            <div>
                <header className="headercenter">
                    <h1>Donations retrieved</h1>
                </header>
                <main style={{ textAlign: 'center', marginTop: '20px' }}>
                    {/* Loading state shown while the API request is in progress */}
                    <p>Loading donations...</p>
                </main>
            </div>
        );
    }

    if (error) {
        return (
            <div>
                <header className="headercenter">
                    <h1>Donations retrieved</h1>
                </header>
                <main style={{ textAlign: 'center', marginTop: '20px', color: 'red' }}>
                    {/* Display any error messages from the fetch */}
                    <p>Error loading data: {error}</p>
                    <p>Please ensure your database is accessible and the API route is correctly configured.</p>
                </main>
            </div>
        );
    }

    return (
        <div>
            <header className="headercenter">
                <h1>Donations retrieved</h1>
            </header>
            <main style={{ padding: '20px' }}>
                {donations.length === 0 ? (
                    // No donations case
                    <p style={{ textAlign: 'center' }}>No donations found in the database.</p>
                ) : (
                    // Render a simple table of donations
                    <table style={{ width: '100%', borderCollapse: 'collapse', marginTop: '20px' }}>
                        <thead>
                            <tr style={{ backgroundColor: '#f2f2f2' }}>
                                <th style={tableHeaderStyle}>ID</th>
                                <th style={tableHeaderStyle}>Donor Name</th>
                                <th style={tableHeaderStyle}>Amount</th>
                                <th style={tableHeaderStyle}>Donation Date</th>
                                <th style={tableHeaderStyle}>Purpose</th>
                            </tr>
                        </thead>
                        <tbody>
                            {donations.map((donation) => (
                                <tr key={donation.iddonation} style={{ borderBottom: '1px solid #ddd' }}>
                                    <td style={tableCellStyle}>{donation.iddonation}</td>
                                    <td style={tableCellStyle}>{donation.name}</td>
                                    <td style={tableCellStyle}>${donation.amount}</td>
                                    <td style={tableCellStyle}>{new Date(donation.date).toLocaleDateString()}</td>
                                    <td style={tableCellStyle}>{donation.purpose || 'N/A'}</td>
                                </tr>
                            ))}
                        </tbody>
                    </table>
                )}
            </main>
        </div>
    );
}

// Basic inline styles for the table for demonstration purposes
const tableHeaderStyle: React.CSSProperties = {
    padding: '12px 8px',
    border: '1px solid #ddd',
    textAlign: 'left',
    fontWeight: 'bold',
};

const tableCellStyle: React.CSSProperties = {
    padding: '8px',
    border: '1px solid #ddd',
    textAlign: 'left',
};
