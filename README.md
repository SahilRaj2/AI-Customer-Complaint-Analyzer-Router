# AI Customer Complaint Analyzer & Router


### Project Objective
Build an AI-powered customer complaint analysis and routing system that can understand incoming complaints, classify them into appropriate categories, identify customer sentiment, assign urgency, recommend resolutions, calculate SLA deadlines, create Jira tickets, and notify the responsible department through Slack.

The objective is to reduce repetitive manual work in customer support operations, improve complaint handling, and provide better visibility into complaint status and resolution timelines.

Website Link :- https://sahil-ai-customer-complaint-analyzer-router.streamlit.app/

Google Sheet Logs :- https://docs.google.com/spreadsheets/d/1FeucGsCJNHhQ92HFhv7wZZPKyvE-afYBgwM0qqzX7tA/edit?gid=0#gid=0

### Problem
Companies receive customer complaints through multiple channels, such as emails and online forms. Customer support teams often need to manually:

- Read and understand each complaint.
- Identify its category and department.
- Determine customer sentiment and urgency.
- Decide the appropriate resolution.
- Forward complaints to the responsible team.
- Track complaints and monitor resolution timelines.

This manual process can lead to delayed responses, inconsistent prioritization, incorrect routing, duplicate effort, and difficulty tracking unresolved complaints.

### Solution
The proposed solution is an AI-powered complaint analysis and routing agent built using n8n workflow automation and Google Gemini.

The system accepts complaints through a Streamlit web form and Gmail. Gemini analyzes each complaint and generates structured information, including category, sentiment, urgency, department, summary, and recommended action.

Based on the analysis, the workflow calculates SLA deadlines, records complaint information in Google Sheets, creates a Jira ticket with the appropriate priority, and sends department-specific notifications through Slack.

This is more than a chatbot: it connects AI-based analysis with operational actions through workflow automation.

### Agent Workflow

1. **Complaint Intake:** Accept complaints through Streamlit Web Form or Gmail.
2. **Input Normalization:** Prepare Complaint node standardizes incoming data from different sources.
3. **Complaint Identification:** Generate a unique Complaint ID for tracking.
4. **AI Classification:** Gemini identifies the complaint category, sentiment, urgency, and department.
5. **Structured Output Validation:** Structured Output Parser ensures the AI response follows the expected JSON structure.
6. **SLA Calculation:** Calculate first-response and resolution deadlines based on complaint urgency.
7. **Complaint Logging:** Store complaint details and AI-generated analysis in Google Sheets.
8. **Jira Ticket Creation:** Create a Jira issue based on High, Medium, or Low urgency.
9. **Department Routing:** Route the complaint according to its assigned department.
10. **Slack Notification:** Send a notification to the relevant department's Slack channel.
11. **Complaint Tracking:** Use the Complaint ID and Jira ticket to track the complaint and its resolution.

### Architecture

```text
          Customer
              |
       ┌──────┴──────┐
       |             |
  Streamlit       Gmail
  Web Form        Trigger
       |             |
       |        Get a Message
       |             |
       └──────┬──────┘
              |
       Prepare Complaint
              |
         Edit Fields
       (Complaint ID)
              |
           AI Agent
        (Google Gemini)
              |
    Structured Output Parser
              |
        Calculate SLA
              |
       Google Sheets
       (Complaint Log)
              |
       Urgency Routing
        /     |     \
      High  Medium   Low
        |     |      |
      Jira  Jira    Jira
      Ticket Ticket Ticket
        \     |     /
       Department Routing
              |
       ┌──────┼──────────┐
       |      |          |
   Customer Order     Finance
    Support Operations
       |      |          |
       └──────┴──────────┘
              |
       Technical Support
              |
       Slack Notifications
```

### AI Output Schema

The AI Agent generates the following structured information:

- **Category:** Identified complaint category.
- **Sentiment:** Positive, Neutral, or Negative.
- **Urgency:** High, Medium, or Low.
- **Summary:** Short explanation of the complaint.
- **Department:** Responsible department.
- **Recommended Action:** Suggested resolution or next action.

The workflow also generates and maintains:

- Complaint ID
- Customer Name
- Customer Email
- Submission Timestamp
- First Response Deadline
- Resolution Deadline
- SLA Status
- Jira Issue Key and Ticket Link

### Complaint Categories

The system classifies complaints into eight categories:

1. Order & Delivery
2. Product or Service Quality
3. Payment & Billing
4. Return & Refund
5. Account Issues
6. Technical Issues
7. Customer Service
8. Other

### Department Mapping

| Department | Assigned Complaint Categories |
|---|---|
| Customer Support | Account Issues, Customer Service, Other |
| Order Operations | Order & Delivery, Return & Refund, Product or Service Quality |
| Finance | Payment & Billing |
| Technical Support | Technical Issues |

### Priority Policy

| Priority | Description |
|---|---|
| High | Serious issues requiring immediate attention, such as damaged deliveries, financial loss, or critical problems. |
| Medium | Issues requiring timely attention, such as delayed orders, refund delays, or replacement requests. |
| Low | General queries, minor issues, and non-urgent requests. |

### SLA Policy

The workflow calculates deadlines based on the assigned urgency.

| Priority | First Response Target | Resolution Target |
|---|---:|---:|
| High | 15 minutes | 12 hours |
| Medium | 1 hour | 24 hours |
| Low | 4 hours | 72 hours |

These are prototype calendar-hour targets, not contractual business-hour SLAs.

### Technology Stack

- **n8n:** Workflow orchestration and automation.
- **Google Gemini:** AI-based complaint classification and analysis.
- **Streamlit:** Customer complaint submission interface.
- **Python:** Streamlit application development.
- **Google Sheets:** Centralized complaint tracking and record management.
- **Jira:** Complaint ticket creation and tracking.
- **Slack:** Department-wise notifications.
- **Gmail:** Email-based complaint intake.

### Current Implementation Status

**Implemented and tested:**
- Streamlit complaint submission form.
- Gmail complaint intake.
- Common complaint data preparation.
- Unique Complaint ID generation.
- Gemini-based complaint classification.
- Structured JSON output.
- SLA deadline calculation.
- Google Sheets complaint logging.
- Jira ticket creation for all three urgency levels.
- Jira priority mapping for High, Medium, and Low.
- Department-wise routing.
- Slack notifications with Jira ticket details.

**Pending enhancements:**
- Automatically map SLA resolution deadlines to Jira Due Date.
- Monitor SLA deadlines and identify overdue complaints.
- Implement automated reminders and escalation notifications.
- Improve complaint response tracking and ticket lifecycle monitoring.

### Business Benefits

1. **Reduced Manual Work:** Automates repetitive complaint reading, classification, prioritization, and routing.
2. **Faster Complaint Handling:** Helps teams identify urgent complaints and take action sooner.
3. **Improved Routing Accuracy:** Directs complaints to the appropriate department.
4. **Centralized Tracking:** Maintains complaint records in Google Sheets and Jira.
5. **Better Team Communication:** Sends department-specific Slack notifications.
6. **SLA Visibility:** Calculates response and resolution deadlines to help teams manage service commitments.
7. **Scalability:** Supports complaint intake from multiple channels and can be extended with additional integrations.

### Important Limitations

This project is an internship prototype. AI-generated classifications and recommended actions should be reviewed when necessary. The system does not independently guarantee complaint resolution.

Production deployment would require secure credential management, access controls, organization-specific complaint policies, monitoring, error handling, and proper SLA escalation rules.
