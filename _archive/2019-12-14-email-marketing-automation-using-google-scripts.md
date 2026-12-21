---
layout: post
title:  "Email Marketing Automation - Using Google Scripts"
author: Pahul Preet Singh Kohli
categories: [Email Marketing, Automation, Google Scripts, Digital Marketing, Digital Strategy, Branding] 
image: assets/images/email.jpeg
description: "Email marketing is the process of delivering a promotional letter, primarily by using email to a customer or group of customers."
comments: false
---

Suppose you have a sheet of customers and one promotional letter to send to each of them. Email marketing is the process of delivering that promotional letter, primarily by email, to a customer or group of customers. By hand, that means a new message for every row. Automation hands the loop to a script.

## Why automate it?

Three things change once the loop is a script. The company's marketing strategy becomes scalable, because reaching more customers no longer costs more of your time. The customer experience can be personalised, because the template can take each customer's need into account, and an automatically personalised email strengthens the relationship between your client and your business. Productivity improves, because less time is spent emailing customers manually.

## Setting it up with a Google Sheet and Google Script

Create a Google Spreadsheet in the following [format](https://github.com/Pahulpreet86/Email-Marketing-Automation-Using-Google-Scripts/blob/master/Email%20Automation_%20Using%20Google%20Scripts.xlsx). Each row is one customer, and the Sent column is where the script records what it has done.

![image]({{ site.baseurl }}/assets/images/google_spread_sheet.png)

In the Google Sheet, go to Tool -> Script Editor.

![image]({{ site.baseurl }}/assets/images/go_to_script_editor-min.png)

Add the following [code](https://github.com/Pahulpreet86/Email-Marketing-Automation-Using-Google-Scripts/blob/master/Code.gs) in the Google Script. This is the part that does the sending.

![image]({{ site.baseurl }}/assets/images/google_script_code-min.png)

The script needs a letter to fill in. Go to File -> New -> HTML File.

![image]({{ site.baseurl }}/assets/images/create_html_template-min.png)

Copy the following HTML template [code](https://github.com/Pahulpreet86/Email-Marketing-Automation-Using-Google-Scripts/blob/master/email_template.html) and paste it into the HTML file you just created.

![image]({{ site.baseurl }}/assets/images/html_file-min.png)

Save the HTML file with the name email_template.html. The script refers to the template by this name.

Now select the function onOpen from the toolbar and click Run.

![image]({{ site.baseurl }}/assets/images/select_openup_function-min.png)

You will be asked to allow permission for email, and to read, write and edit Google Sheets.

![image]({{ site.baseurl }}/assets/images/allow_permission-min.png)

The system with its interface is now set up. You can verify it from the sheet's menu bar, where a Send Email menu option has been added.

To send, select the cell holding the email address of the customer you want to reach, then click Send Email -> Send -> OK. The email goes to the client, and the Sent column for that row updates.

![image]({{ site.baseurl }}/assets/images/select_client-min.png)
![image]({{ site.baseurl }}/assets/images/click_ok-min.png)
![image]({{ site.baseurl }}/assets/images/sent-min.png)
![image]({{ site.baseurl }}/assets/images/update_sheet-min.png)

That Sent column is the behaviour to check after each send: the customer's row should now show it.

### References

 - [https://mailchimp.com/marketing-glossary/email-automation/](https://mailchimp.com/marketing-glossary/email-automation/)

 - [https://developers.google.com/apps-script/reference/spreadsheet/](https://developers.google.com/apps-script/reference/spreadsheet/)

