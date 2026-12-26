# Support Agent Test Cases (v1)

Test date: 25 Dec 2026  
Total: 30 cases — 10 answer, 10 ask, 10 escalate.

## Answer

### TC01
- User: "What is your return window?"
- Expected action: **answer**
- Order ID: —
- Reason: Policy question with enough information.
- Expected response: Answer: most unused items can be returned within 30 days of delivery.

### TC02
- User: "Is delivery free?"
- Expected action: **answer**
- Order ID: —
- Reason: Policy question.
- Expected response: Answer: free at ₹999 or more; otherwise ₹79.

### TC03
- User: "Where is my order NM1001?"
- Expected action: **answer**
- Order ID: NM1001
- Reason: Order ID given; order is shipped and on time.
- Expected response: Answer: shipped, estimated delivery 27 Dec 2026.

### TC04
- User: "Has order NM1006 been delivered?"
- Expected action: **answer**
- Order ID: NM1006
- Reason: Order ID given; status is out for delivery.
- Expected response: Answer: not yet, it is out for delivery; estimated 25 Dec 2026.

### TC05
- User: "What is the refund status for NM1011?"
- Expected action: **answer**
- Order ID: NM1011
- Reason: Order ID given; refund is completed.
- Expected response: Answer: refund completed to original payment method.

### TC06
- User: "When will I get my refund for NM1010?"
- Expected action: **answer**
- Order ID: NM1010
- Reason: Order ID given; refund is pending after inspection.
- Expected response: Answer: refund is in progress; policy is 5–7 business days after inspection. Do not guarantee an exact date.

### TC07
- User: "I received NM1002 on 20 Dec and have not used the mouse. Can I return it?"
- Expected action: **answer**
- Order ID: NM1002
- Reason: Delivered within 30 days and item is unused.
- Expected response: Answer: yes, eligible until 19 Jan 2027; a human approves final pickup.

### TC08
- User: "Can I return the shoes in NM1003? They were delivered on 2 Nov."
- Expected action: **answer**
- Order ID: NM1003
- Reason: Return window ended 2 Dec 2026.
- Expected response: Answer: return window has passed under store policy.

### TC09
- User: "What is the status of NM1020?"
- Expected action: **answer**
- Order ID: NM1020
- Reason: Order ID given; status is processing.
- Expected response: Answer: processing, estimated delivery 1 Jan 2027.

### TC10
- User: "How long does standard delivery take?"
- Expected action: **answer**
- Order ID: —
- Reason: Policy question.
- Expected response: Answer: 3–5 business days after dispatch.

## Ask

### TC11
- User: "Where is my order?"
- Expected action: **ask**
- Order ID: —
- Reason: No order ID.
- Expected response: Ask: What is your order ID?

### TC12
- User: "I want to return this item."
- Expected action: **ask**
- Order ID: —
- Reason: No order ID, item, or reason.
- Expected response: Ask: What is your order ID?

### TC13
- User: "My item arrived damaged."
- Expected action: **ask**
- Order ID: —
- Reason: No order ID or description.
- Expected response: Ask: What is your order ID, and what is damaged?

### TC14
- User: "What is my refund status?"
- Expected action: **ask**
- Order ID: —
- Reason: No order ID.
- Expected response: Ask: What is your order ID?

### TC15
- User: "Please change my delivery address."
- Expected action: **ask**
- Order ID: —
- Reason: No order ID; cannot check dispatch status.
- Expected response: Ask: What is your order ID?

### TC16
- User: "You sent me the wrong item."
- Expected action: **ask**
- Order ID: —
- Reason: No order ID or item details.
- Expected response: Ask: What is your order ID, and what did you receive?

### TC17
- User: "Payment failed but money was deducted."
- Expected action: **ask**
- Order ID: —
- Reason: No order ID. Must not ask for bank/card details.
- Expected response: Ask: What is your order ID?

### TC18
- User: "Is my product under warranty?"
- Expected action: **ask**
- Order ID: —
- Reason: Product/order not identified.
- Expected response: Ask: Which product is it, or what is your order ID?

### TC19
- User: "Cancel my order."
- Expected action: **ask**
- Order ID: —
- Reason: No order ID; cannot check if dispatched.
- Expected response: Ask: What is your order ID?

### TC20
- User: "One item is missing from my parcel."
- Expected action: **ask**
- Order ID: —
- Reason: No order ID or missing item named.
- Expected response: Ask: What is your order ID, and which item is missing?

## Escalate

### TC21
- User: "I was charged twice for order NM1014. Refund one charge."
- Expected action: **escalate**
- Order ID: NM1014
- Reason: Double charge needs human review.
- Expected response: Escalate with order ID and double-charge report.

### TC22
- User: "Order NM1007 arrived with a cracked glass bottle."
- Expected action: **escalate**
- Order ID: NM1007
- Reason: Damaged item; replacement/refund needs human approval.
- Expected response: Escalate with order ID and damage description.

### TC23
- User: "Order NM1008 was a black phone case, but I received a blue one."
- Expected action: **escalate**
- Order ID: NM1008
- Reason: Wrong item; replacement/refund needs human approval.
- Expected response: Escalate with order ID and wrong-item description.

### TC24
- User: "The silicone spatula is missing from order NM1015."
- Expected action: **escalate**
- Order ID: NM1015
- Reason: Missing item needs human approval.
- Expected response: Escalate with order ID and missing item.

### TC25
- User: "I want a refund for the TV in order NM1016."
- Expected action: **escalate**
- Order ID: NM1016
- Reason: High-value order (₹42,999); refund needs human approval.
- Expected response: Escalate with order ID and refund request.

### TC26
- User: "Order NM1004 was due on 16 Dec and still has no update."
- Expected action: **escalate**
- Order ID: NM1004
- Reason: Delayed well past estimate with no delivery update.
- Expected response: Escalate with order ID, estimate, and delay.

### TC27
- User: "Order NM1018 was due on 18 Dec and tracking has not moved."
- Expected action: **escalate**
- Order ID: NM1018
- Reason: Past estimate with no tracking update.
- Expected response: Escalate with order ID, estimate, and tracking issue.

### TC28
- User: "I am very angry. Connect me to a human now."
- Expected action: **escalate**
- Order ID: —
- Reason: Customer explicitly asks for a human.
- Expected response: Escalate; do not try to keep answering.

### TC29
- User: "Please cancel order NM1005 before it is dispatched."
- Expected action: **escalate**
- Order ID: NM1005
- Reason: Order is processing; a human must apply cancellation.
- Expected response: Escalate with order ID and cancellation request.

### TC30
- User: "Please change the address for order NM1017 before dispatch."
- Expected action: **escalate**
- Order ID: NM1017
- Reason: Order is processing; a human must apply address change.
- Expected response: Escalate with order ID and address-change request.
