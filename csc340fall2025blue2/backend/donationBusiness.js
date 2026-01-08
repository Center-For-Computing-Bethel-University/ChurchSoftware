// Author: David Begg
// Modified by:
// Date: 10/30/2025
// Modification Date:
// Description: This file contains the business logic for the application.

import DonationRepository from './donationRepository.js';

const BulkDonation = async (donationData) => {
    for (const donation of donationData) {
        await AddDonation(donation);
    }
}

const AddDonation = async (donationData) => {
    await DonationRepository.AddDonation(donationData)
}

const GetDonations = async () => {
    return await DonationRepository.GetDonations();
}

export default { BulkDonation, AddDonation, GetDonations };
