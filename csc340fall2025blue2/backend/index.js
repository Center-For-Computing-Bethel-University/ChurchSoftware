// Author: David Begg
// Modified by:
// Date: 10/30/2025
// Modification Date:
// Description: This file contains the logic for the application.

import express from 'express'
import DonationLogic from './donationBusiness.js'
import swaggerUi from 'swagger-ui-express';
import swaggerDocument from './swagger.json' with { type: 'json' };
import dotenv from "dotenv";

const app = express()
dotenv.config({ path: './.development.env' })

// Donations
app.get('/api/v1/donations', async (req, res) => {
    try {
        let result = await DonationLogic.GetDonations();
        res.status(200).send(result);
    } catch (error) {
        console.log(error);
    }
})

app.listen(process.env.NODE_PORT, () => {
    console.log(`Example app listening on port ${process.env.NODE_PORT}`)
})

app.use('/api-docs', swaggerUi.serve, swaggerUi.setup(swaggerDocument));
