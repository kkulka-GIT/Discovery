# Universal AI Business Onboarding

D-0001 · Hypothesis · [Polski](README.md) · [Index](../README.md)

## Problem

An assistant may find a service without having a reliable way to request it or determine that it has been confirmed. A business owner may need help describing which actions are available.

## Use case

A person with low vision needed a taxi. Their personal AI assistant found an operator and a phone number, planned the trip and estimated the price. It could not book a car independently. This is one account. The reason remains unknown.

## Proposals

“Give me your website address and I’ll help you discover what AI could do for your business.”

A proposed onboarding agent would help the provider. The customer's personal assistant would have a separate role and separate permissions.

1. Agree on the scope. Review the public website for services, information, channels and barriers. Record sources, dates and uncertainties.
2. Interview an authorized person by text or voice. Fill gaps about terms, prices, cancellation, confirmation and accessibility. Offer corrections without recording conversations.
3. Agree on a service description. Distinguish reading information, sending a request and receiving confirmation. Describe minimum inputs, consent, evidence of success, expiry and human support.
4. Choose the simplest useful option. A clearer page or accessible form may suffice. Structured data such as JSON may describe the service. An API or MCP adapter is optional and depends on real capabilities.
5. Generate a scoped prototype and test synthetic success, rejection, withdrawal, duplicate requests, stale prices and unknown outcomes. Check status before any retry.
6. Support deployment only with permission, limited access and a rollback plan. Obtain the customer's explicit approval of terms before a consequential action. Report only what the provider confirms.
7. Assign responsibility for checking information. Pause affected actions when information is stale or disputed.

For taxis, distinguish a call from a booking. A psychotherapy practice can explain first contact without asking for clinical details. A grocer can distinguish a product list from stock. A garage can separate a quote from consent to repairs. A hairdresser can separate a displayed slot from a confirmed appointment. A public office can distinguish guidance, submission and proof of receipt.

## Limitations

There is no live agent, booking channel or monitoring service. Businesses may have no API or decline integration. Respect that choice and preserve an accessible human route. No vendor, model or protocol is required.

## Open questions

How can authority be verified? How can phone-only providers confirm or cancel a request? What needs to be read aloud before consent? How do we withdraw stale descriptions? When does a simple form suffice?

## Evaluation

We predict that an interview improves the accuracy of service descriptions without inventing actions. In a planned pilot, compare website-only and interview-assisted descriptions against a prearranged answer key for a fictional taxi operator and salon. Score channel, required inputs, response meaning, cancellation and information validity for each. An independent reviewer should find more correct fields in both cases and zero unsupported promises before a wider test. The pilot has not run. [E-0001](../../experiments/0001-service-handoff/README.md) concerns only the wording of user-facing messages.

## History

- 2026-12-15 — Recorded the original observation and hypothesis, separated provider and customer roles and drafted three scenarios.
