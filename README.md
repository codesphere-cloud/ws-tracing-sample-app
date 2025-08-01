# Sample App
> For generating tracing data. This workspace's requests are being traced.

> **DO NOT EDIT**: This is used in integration tests for tracing. Before changing, make sure it does not break the integration tests.

Nothing fancy, just start a few servers (`server-1`, `server-2`, `server-3`) and have them respond to any http request they get.

You can specify following parameters:
- `status` -> The server will respond with this http status
- `delay` -> The server will sleep this many ms before responding
