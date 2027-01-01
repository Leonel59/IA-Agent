# Domain Security Policy (Active — Authority A2)

All mutating endpoints MUST validate required input fields on the server and return HTTP `400` on invalid payloads before calling persistence services.
