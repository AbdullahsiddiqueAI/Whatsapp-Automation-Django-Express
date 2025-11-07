const { Client, LocalAuth } = require("whatsapp-web.js");
const qrcode = require("qrcode-terminal");
const axios = require("axios");
require("dotenv").config();

// Configuration
const DJANGO_API_URL =
  process.env.DJANGO_API_URL || "http://127.0.0.1:8000/api";
const ENABLE_AUTO_PROCESSING =
  process.env.ENABLE_AUTO_PROCESSING === "true" || false;

// Use local auth to avoid re-scanning QR each time
const client = new Client({
  authStrategy: new LocalAuth(),
});

// Function to validate if message contains relevant profile information
function isValidProfileMessage(messageContent) {
  const text = messageContent.toLowerCase();

  // Keywords that indicate profile-related content
  const profileKeywords = [
    "name",
    "age",
    "gender",
    "male",
    "female",
    "marital",
    "single",
    "divorced",
    "widowed",
    "height",
    "caste",
    "education",
    "degree",
    "bachelor",
    "master",
    "phd",
    "job",
    "work",
    "profession",
    "occupation",
    "location",
    "city",
    "sect",
    "family",
    "requirements",
    "phone",
    "contact",
    "number",
    "rishta",
    "shadi",
    "nikah",
    "proposal",
  ];

  // Check if message contains any profile-related keywords
  const hasProfileKeywords = profileKeywords.some((keyword) =>
    text.includes(keyword)
  );

  // Check for common patterns like "Name:", "Age:", etc.
  const hasProfilePatterns =
    /(name|age|gender|location|education|job|phone)[:\s]/i.test(text);

  // Check if message is too short (likely not a profile)
  const isTooShort = text.length < 10;

  // Check if message contains mostly random characters or gibberish
  const hasRandomChars = /[a-z]{10,}/i.test(text) && !hasProfileKeywords;

  // Check for common non-profile patterns
  const nonProfilePatterns = [
    /^[a-z\s]{20,}$/i, // Long strings of letters without numbers or special chars
    /^[0-9\s]+$/, // Only numbers and spaces
    /^[^\w\s]+$/, // Only special characters
    /(hello|hi|hey|good|morning|evening|night|bye|thanks|thank you)/i, // Common greetings
  ];

  const isNonProfile = nonProfilePatterns.some((pattern) => pattern.test(text));

  // Message is valid if it has profile keywords/patterns and is not too short or random
  const isValid =
    (hasProfileKeywords || hasProfilePatterns) &&
    !isTooShort &&
    !hasRandomChars &&
    !isNonProfile;

  console.log(`🔍 Message validation:`, {
    hasProfileKeywords,
    hasProfilePatterns,
    isTooShort,
    hasRandomChars,
    isNonProfile,
    isValid,
  });

  return isValid;
}

// Function to send message to Django API
async function processMessageWithAPI(messageContent, senderInfo, chatInfo) {
  try {
    // Validate message before processing
    if (!isValidProfileMessage(messageContent)) {
      console.log(
        "❌ Message does not contain relevant profile information - skipping"
      );
      return {
        success: false,
        error: "Message does not contain relevant profile information",
        skipped: true,
      };
    }

    console.log("🤖 Processing message with Django API...");

    const response = await axios.post(
      `${DJANGO_API_URL}/process/`,
      {
        content: messageContent,
      },
      {
        headers: {
          "Content-Type": "application/json",
        },
        timeout: 30000, // 30 seconds timeout
      }
    );

    if (response.status === 201) {
      const profileData = response.data.data;
      console.log("✅ Message processed successfully!");
      console.log("📋 Extracted Profile Data:");
      console.log(`   Name: ${profileData.name || "N/A"}`);
      console.log(`   Age: ${profileData.age || "N/A"}`);
      console.log(`   Gender: ${profileData.gender || "N/A"}`);
      console.log(`   Location: ${profileData.location || "N/A"}`);
      console.log(`   Education: ${profileData.education || "N/A"}`);
      console.log(`   Job: ${profileData.job || "N/A"}`);

      return {
        success: true,
        data: profileData,
        message: "Profile extracted successfully",
      };
    } else {
      console.log("⚠️ Unexpected response from API");
      return {
        success: false,
        error: "Unexpected API response",
      };
    }
  } catch (error) {
    console.error("❌ Error processing message with API:", error.message);

    if (error.response) {
      console.error("API Error Response:", error.response.data);
      return {
        success: false,
        error: error.response.data.error || "API processing failed",
      };
    } else if (error.code === "ECONNREFUSED") {
      console.error(
        "❌ Django server is not running. Please start it with: python manage.py runserver"
      );
      return {
        success: false,
        error: "Django server not accessible",
      };
    } else {
      return {
        success: false,
        error: error.message,
      };
    }
  }
}

// Function to send response back to WhatsApp (COMMENTED OUT)
async function sendWhatsAppResponse(message, responseData) {
  try {
    if (responseData.success) {
      const profile = responseData.data;
      const responseText =
        `✅ *Profile Extracted Successfully!*\n\n` +
        `*Name:* ${profile.name || "N/A"}\n` +
        `*Age:* ${profile.age || "N/A"}\n` +
        `*Gender:* ${profile.gender || "N/A"}\n` +
        `*Marital Status:* ${profile.marital_status || "N/A"}\n` +
        `*Height:* ${profile.height || "N/A"}\n` +
        `*Caste:* ${profile.caste || "N/A"}\n` +
        `*Education:* ${profile.education || "N/A"}\n` +
        `*Job:* ${profile.job || "N/A"}\n` +
        `*Location:* ${profile.location || "N/A"}\n` +
        `*Sect:* ${profile.sect || "N/A"}\n` +
        `*Phone:* ${profile.phone || "N/A"}\n\n` +
        `*Family Info:* ${profile.family_info || "N/A"}\n` +
        `*Requirements:* ${profile.requirements || "N/A"}`;

      // COMMENTED OUT: await message.reply(responseText);
      console.log("📤 Would send reply:", responseText);
    } else {
      const errorText = `❌ *Processing Failed*\n\n${responseData.error}`;
      // COMMENTED OUT: await message.reply(errorText);
      console.log("📤 Would send error reply:", errorText);
    }
  } catch (error) {
    console.error("❌ Error sending WhatsApp response:", error.message);
  }
}

client.on("qr", (qr) => {
  console.clear();
  console.log("📱 Scan this QR code to login to WhatsApp:");
  qrcode.generate(qr, { small: true });
});

client.on("ready", () => {
  console.log("✅ WhatsApp client is ready!");
  console.log(`🌐 Django API URL: ${DJANGO_API_URL}`);
  console.log(
    `🤖 Auto Processing: ${ENABLE_AUTO_PROCESSING ? "Enabled" : "Disabled"}`
  );
  console.log("🔇 REPLY MODE: DISABLED (messages will be logged but not sent)");
  console.log("\n📋 Available Commands:");
  console.log("   /process <message> - Process a message manually");
  console.log("   /help - Show this help message");
  console.log("   /status - Check API connection");
});

client.on("message", async (message) => {
  const chat = await message.getChat();
  const sender = await message.getContact();
  const timestamp = new Date(message.timestamp * 1000).toISOString();
  const messageContent = message.body.trim();

  // Log message details
  console.log("\n" + "=".repeat(50));
  console.log(`📨 Message from: ${sender.pushname || sender.number}`);
  console.log(`👥 Group: ${chat.name}`);
  console.log(`🕒 Time: ${timestamp}`);
  console.log(`💬 Content: ${messageContent}`);

  // Handle commands
  if (messageContent.startsWith("/")) {
    const [command, ...args] = messageContent.split(" ");

    switch (command.toLowerCase()) {
      case "/process":
        if (args.length === 0) {
          // COMMENTED OUT: await message.reply("❌ Please provide a message to process.\nUsage: /process <message>");
          console.log("📤 Would send: Please provide a message to process");
          return;
        }
        const processContent = args.join(" ");
        const result = await processMessageWithAPI(
          processContent,
          sender,
          chat
        );

        if (result.skipped) {
          console.log("⏭️ Message skipped - not a profile message");
        } else {
          // COMMENTED OUT: await sendWhatsAppResponse(message, result);
          console.log("📤 Would send WhatsApp response for processed message");
        }
        break;

      case "/help":
        const helpText =
          `🤖 *Rishta Profile Bot Commands*\n\n` +
          `*/process <message>* - Process a matrimonial message\n` +
          `*/help* - Show this help message\n` +
          `*/status* - Check API connection\n\n` +
          `*Example:*\n` +
          `\`/process Name: Aisha Khan, Age: 25, Gender: Female, Education: BS Computer Science\``;
        // COMMENTED OUT: await message.reply(helpText);
        console.log("📤 Would send help:", helpText);
        break;

      case "/status":
        try {
          const statusResponse = await axios.get(`${DJANGO_API_URL}/`);
          const statusText = `✅ *API Status: Connected*\n\nAPI Version: ${statusResponse.data.version}`;
          // COMMENTED OUT: await message.reply(statusText);
          console.log("📤 Would send status:", statusText);
        } catch (error) {
          const errorText = `❌ *API Status: Disconnected*\n\nError: ${error.message}`;
          // COMMENTED OUT: await message.reply(errorText);
          console.log("📤 Would send status error:", errorText);
        }
        break;

      default:
        // COMMENTED OUT: await message.reply("❌ Unknown command. Use /help for available commands.");
        console.log(
          "📤 Would send: Unknown command. Use /help for available commands."
        );
    }
    return;
  }

  // Auto-processing (if enabled)
  if (ENABLE_AUTO_PROCESSING && messageContent.length > 10) {
    console.log("🤖 Auto-processing message...");
    const result = await processMessageWithAPI(messageContent, sender, chat);

    if (result.skipped) {
      console.log("⏭️ Message skipped - not a profile message");
    } else {
      // COMMENTED OUT: await sendWhatsAppResponse(message, result);
      console.log("📤 Would send auto-processing response");
    }
  }
});

// Error handling
client.on("auth_failure", (msg) => {
  console.error("❌ Authentication failed:", msg);
});

client.on("disconnected", (reason) => {
  console.log("❌ WhatsApp client disconnected:", reason);
});

// Start the client
client.initialize();
