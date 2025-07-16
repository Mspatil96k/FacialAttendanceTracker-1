# Twilio Free Plan Setup Guide

## Getting Started with Twilio Free Plan

The SMS functionality in this attendance system uses Twilio's free plan, which gives you:
- $15.50 in free credit when you sign up
- Ability to send SMS to verified phone numbers only
- Access to all Twilio APIs

## Step-by-Step Setup

### 1. Create Twilio Account
1. Go to [twilio.com](https://twilio.com)
2. Click "Sign up free"
3. Fill in your details and verify your email
4. Complete phone verification (this becomes your first verified number)

### 2. Get Your Credentials
1. After login, go to the Twilio Console Dashboard
2. Find your **Account SID** and **Auth Token** in the "Account Info" section
3. Copy these values - you'll need them for the environment variables

### 3. Get a Phone Number
1. In the Twilio Console, go to "Phone Numbers" > "Manage" > "Buy a number"
2. Choose a free trial number (usually starts with +1)
3. This will be your `TWILIO_PHONE_NUMBER`

### 4. Verify Phone Numbers (Important for Free Plan)
To send SMS to any phone number on the free plan, you must verify it first:

1. Go to "Phone Numbers" > "Manage" > "Verified Caller IDs"
2. Click "Add a new number"
3. Enter the phone number you want to send SMS to
4. Twilio will call/text you with a verification code
5. Enter the code to verify the number

### 5. Configure Environment Variables
In your Replit project, set these environment variables:
- `TWILIO_ACCOUNT_SID`: Your Account SID from step 2
- `TWILIO_AUTH_TOKEN`: Your Auth Token from step 2  
- `TWILIO_PHONE_NUMBER`: Your Twilio phone number from step 3 (include +1)

## Testing SMS
1. Log into the admin dashboard (admin/admin123)
2. Find the "SMS Test" section
3. Enter a verified phone number
4. Click "Send Test SMS"

## Free Plan Limitations
- **Verified Numbers Only**: You can only send SMS to phone numbers you've verified in the Twilio Console
- **Credit Limit**: $15.50 free credit (each SMS costs ~$0.0075)
- **Twilio Branding**: SMS messages include "Sent from your Twilio trial account"

## For Production Use
To send SMS to any number without verification:
1. Upgrade your Twilio account by adding a payment method
2. This removes the verified number restriction
3. You only pay for what you use ($0.0075 per SMS in the US)

## Troubleshooting
- **"Not a verified number" error**: Add the phone number to verified caller IDs
- **Invalid credentials**: Double-check your Account SID and Auth Token
- **Phone number format**: Always include country code (+1 for US/Canada)