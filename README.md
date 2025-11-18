
# **Azure Communication Services – Azure Managed Domain Setup Guide**

---

## **Step 1 — Create Azure Communication Service (ACS) Resource**

1. Sign in to the Azure Portal.
2. Create a new **Azure Communication Service** resource.
3. Choose the subscription, resource group, region, and instance name.
4. Deploy the resource.

This ACS resource will provide the **connection string** needed for sending emails later.

---

## **Step 2 — Create Email Communication Resource**

1. In the Azure Portal, create a new resource:
   **Email Communication Service**
2. Select the same subscription and resource group as your ACS resource.
3. Choose a region and create the resource.
4. Once deployed, open the resource to proceed with domain provisioning.

---

## **Step 3 — Provision an Azure Managed Domain**

You can add the free Azure-managed subdomain using one of the following methods.

---

### **Option 1: 1-Click Add (Quick Setup)**

1. Open the **Overview** page of your Email Communication Service resource.

2. Under **Add a free Azure subdomain**, click the **1-click add** button.

   ![img.png](img.png)

3. Continue to Step 3 in the manual provisioning section.

---

### **Option 2: Manual Provisioning**

1. In the left navigation panel, select **Provision Domains**.

   ![img\_1.png](img_1.png)

2. Click **Add domain** on the upper navigation bar.

3. Select **Azure domain** from the dropdown.

4. Wait for the deployment to complete.

   ![img\_2.png](img_2.png)

5. When deployment finishes, your domain will appear in the domain list.

   ![img\_3.png](img_3.png)

6. Click the domain name to open its overview page.

   ![img\_4.png](img_4.png)

Your Azure Managed Domain is now active and ready to send emails using the default sender address format.

---

## **Next Steps**

* Run your Python function or application using the required ACS connection string.

* Retrieve the **Connection String** from your **Azure Communication Service**:
  **Azure Communication Service → Settings → Keys**

* To get the Azure-managed subdomain:

  1. Open your **Azure Communication Service** resource in the Azure Portal.

  2. In the left menu, scroll to the **Email** section and select **Domains**.

  3. Click on the domain that was automatically provisioned (for example: `AzureManagedDomain`).

  4. On the domain page, select **JSON View** from the top-right area.

  5. In the JSON properties, locate the key:

     ```json
     "mailFromSenderDomain": "1234.azurecomm.net"
     ```

  6. Copy this value — it is your Azure-managed email subdomain.

* Use this domain in your sender address:

  ```
  donotreply@<mailFromSenderDomain>
  ```

---
