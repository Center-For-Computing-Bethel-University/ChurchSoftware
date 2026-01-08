/*****************************************************************************
 * Author:        Lizzie Williams
 * Modifier(s):   Lizzie Williams
 * Project:       Church donation system
 * Component:     Home page for user interface
 * Purpose:       Allow the user to enter donation information, see 
 *                previously entered donations in the batch, and choose to
 *                retrieve donations.
 ****************************************************************************/

"use client"
import Image from 'next/image';
import Link from "next/link";
import { useState, useEffect, ChangeEvent } from "react";

export default function Home() {
  let show;
  show = false;

  const [showCheckInput, setShowCheckInput] = useState(show);

  // Form field state -- these track user input for the donation form

  let donorNameValue;
  donorNameValue = "";

  let amountValue;
  amountValue = "";

  let dateValue;
  dateValue = "";

  let destinationValue;
  destinationValue = "";

  let checkNumberValue;
  checkNumberValue = "";

  let projectListInit: { name: string }[] = [];

  const [donorName, setDonorName] = useState(donorNameValue);
  const [amount, setAmount] = useState(amountValue);
  const [date, setDate] = useState(dateValue);
  const [destination, setDestination] = useState(destinationValue);
  const [checkNumber, setCheckNumber] = useState(checkNumberValue);
  const [projects, setProjects] = useState<{ name: string }[]>(projectListInit);

  const handleCheckChange = (e: ChangeEvent<HTMLInputElement>) => {
    const value = e.target.checked;
    setShowCheckInput(value);
  };

  /* ---------------------------------------------------
     Load project list (populates Destination dropdown)
  --------------------------------------------------- */
  useEffect(() => {
    async function loadProjects() {
      try {
        let res;
        res = await fetch("/api/projects");     // <-- you must create this small endpoint

        let data;
        data = await res.json();

        setProjects(data);
      } catch (error) {
        console.error("Failed to load projects", error);
      }
    }
    loadProjects();
  }, []);

  /* ---------------------------------------------------
     Add or fetch giver by name
  --------------------------------------------------- */
  async function getOrCreateGiver(name: string): Promise<number> {
    let response;
    response = await fetch("/api/giver?name=" + encodeURIComponent(name));

    let result;
    result = await response.json();

    // Giver exists — return ID
    if (result && result.idgiver) return result.idgiver;

    // Otherwise create giver
    let newId;
    newId = Math.floor(Math.random() * 100000000); // random ID

    let payload;
    payload = {
      id: newId,
      name: name,
      type: "I"
    };

    let createRes;
    createRes = await fetch("/api/giver", {
      method: "POST",
      headers: { "Content-Type": "application/json" },
      body: JSON.stringify(payload)
    });

    let created;
    created = await createRes.json();

    return created.idgiver;
  }

  /* ---------------------------------------------------
     Submit donation
  --------------------------------------------------- */
  const handleSubmitDonation = async () => {
    try {
      let giverId;
      giverId = await getOrCreateGiver(donorName);

      let payload;
      payload = {
        giver_id: giverId,
        amount: Number(amount),
        date: date,               // assume MM/DD/YYYY or YYYY-MM-DD
        purpose: destination      // right now this maps to project name
      };

      let response;
      response = await fetch("/api/gcp", {
        method: "POST",
        headers: { "Content-Type": "application/json" },
        body: JSON.stringify(payload)
      });

      let result;
      result = await response.json();

      alert("Donation entered successfully!");

      window.location.reload();
    } catch (error) {
      console.error("Donation submit error:", error);
      alert("Failed to submit donation.");
    }
  };

  const handleRefresh = () => {
    handleSubmitDonation();
  };

  return (
    <div>
      <header className="headerleft">
        <h1>Enter check donation</h1>
      </header>

      <header className="headerright">
        <h2>Completed donation entries</h2>
      </header>

      <header className="bodytextleft">
        <h3>
          {/* Donor name input field */}
          Donor Name:
          <div id="dataenter">
            <input 
              type="text" 
              placeholder="Donor name"
              value={donorName}
              onChange={(e) => { setDonorName(e.target.value); }}
            />
          </div>

          {/* Amount input field (string converted to number on submit) */}
          Amount Given:
          <div id="dataenter">
            <input 
              type="text" 
              placeholder="Amount given"
              value={amount}
              onChange={(e) => { setAmount(e.target.value); }}
            />
          </div>

          {/* Date input -- free-text; formatting handled minimally client-side */}
          Date Donated:
          <div id="dataenter">
            <input
              type="text"
              placeholder="Date given (MM/DD/YYYY)"
              value={date}
              onChange={(e) => { setDate(e.target.value); }}
            />
          </div>

          {/* Destination dropdown populated from the `projects` state */}
          Destination:<br />
          <select 
            id="dropdown"
            value={destination}
            onChange={(e) => { setDestination(e.target.value); }}
          >
            <option value="">Select a destination</option>

            {/* Dynamically populated from DB */}
            {projects.map((p, index) => (
              <option key={index} value={p.name}>
                {p.name}
              </option>
            ))}
          </select>

          {/* Donation type checkboxes. `showCheckInput` toggles check number input */}
          Donation Type:<br />
          <div id="checkbox-container" className="flex gap-6">
            <label className="flex items-center gap-2">
              <input 
                type="checkbox" 
                id="checkCheckbox" 
                name="checkCheckbox"
                onChange={handleCheckChange}
              />
              Check
            </label>

            <label className="flex items-center gap-2">
              <input type="checkbox" id="cashCheckbox" name="cashCheckbox" />
              Cash
            </label>

            <label className="flex items-center gap-2">
              <input type="checkbox" id="onlineCheckbox" name="onlineCheckbox" />
              Online
            </label>
          </div>

            {showCheckInput && (
            <>
              {/* If Check is checked, show a field to enter the check number */}
              Check Number:
              <div id="dataenter">
                <input 
                  type="text" 
                  placeholder="Check number"
                  value={checkNumber}
                  onChange={(e) => { setCheckNumber(e.target.value); }}
                />
              </div>
            </>
          )}
        </h3>
      </header>

      <div className="button">
        <ul className="buttonfont">
          <li>
            <button className="buttonfont" onClick={handleRefresh}>
              Enter donation
            </button>
          </li>
        </ul>
      </div>

      <div className="button">
        <ul className="buttonfont">
          <Link href="/retrieval">
            <li>
              <button className="buttonfont">
                Retrieve donation
              </button>
            </li>
          </Link>
        </ul>
      </div>
    </div>
  );
}
