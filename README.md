Below is a clean, professional, publication-ready **README.md** you can use directly for documentation or GitHub.

---

# **Azure Communication Services – Azure Managed Domain Setup Guide**

This guide walks you through the process of provisioning an **Azure Managed Domain** for Azure Communication Services (ACS) Email. It also compares Azure-managed domains with custom domains and highlights important authentication and service limit considerations.

---

## **Prerequisites**

Before you begin, ensure you have the following:

* **An Azure account with an active subscription**
  If you don’t have one, you can create it for free.

* **An Azure Communication Services Email resource**
  Follow this guide if needed: **Get started with Creating Email Communication Resource**

---

## **Provision an Azure Managed Domain**

Follow the steps below to create and link an Azure Managed Domain to your ACS Email resource.

---

### **Option 1: 1-Click Add (Quick Setup)**

1. Open the **Overview** page of your Email Communication Service resource.

2. Under **Add a free Azure subdomain**, select the **1-click add** button.

   ![img.png](img.png)

3. Continue to Step 3 in Option 2 below.

---

### **Option 2: Manual Provisioning**

1. In the left navigation panel, select **Provision Domains**.

   ![img\_1.png](img_1.png)

2. Click **Add domain** on the top menu bar.

3. In the dropdown, select **Azure domain**.

4. Wait for the deployment to complete.

   ![img\_2.png](img_2.png)

5. After provisioning, you’ll see your new domain in the domain list.

   ![img\_3.png](img_3.png)

6. Select the domain name to open its detailed overview page.

   ![img\_4.png](img_4.png)

Your Azure Managed Domain is now provisioned and ready to use for sending emails.

---

## **Azure Managed Domains vs. Custom Domains**

Use the table below to decide which domain type best fits your requirements:

| **Azure Managed Domains**                                      | **Custom Domains**                             |
| -------------------------------------------------------------- | ---------------------------------------------- |
| **Pros**                                                       | **Pros**                                       |
| - Quick & easy setup                                           | - Emails are sent from your own branded domain |
| - No DNS verification required                                 |                                                |
| **Cons**                                                       | **Cons**                                       |
| - Domain name cannot be personalized                           | - Requires DNS/record verification             |
| - Sender usernames cannot be changed (always `donotreply@...`) | - Slightly longer setup process                |
| - Lower sending volume limits                                  |                                                |
| - Engagement tracking not supported                            |                                                |

---

## **Service Limits**

Both Azure Managed Domains and Custom Domains are subject to ACS Email service limits, including:

* Sending rates
* Message size limits
* Failure thresholds

For detailed limits, refer to:
**Service limits for Azure Communication Services → Email**

---

## **Sender Authentication for Azure Managed Domains**

Azure Communication Services automatically configures all required email authentication protocols (SPF, DKIM, DMARC).
No DNS setup or additional verification is needed for Azure Managed Domains.

---
Here is a cleaner, professional, and properly formatted version:

---

## **Next Steps**

* Run your Python function using the required ACS Email credentials.
* Retrieve the **Connection String** from your Email Communication Service resource:
  **Resource Group → Email Communication Service → Settings → Keys**
* For the sender address, use the Azure-managed domain format:

  ```
  donotreply@<your-azure-managed-subdomain>
  ```


