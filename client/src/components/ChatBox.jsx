import { useState, useEffect } from "react";
import ws from "../websoket";

export default function ChatBox() {
  const [messages, setMessages] = useState([]);
  const [input, setInput] = useState("");

  useEffect(() => {
    ws.onmessage = (event) => {
      setMessages((prev) => [...prev, event.data]);
    };
  }, []);

  const sendMessage = (e) => {
    e.preventDefault();
    if (input.trim()) {
      ws.send(input);
      setInput("");
    }
  };

  return (
    <div className="p-4">
      <div className="border h-64 overflow-y-scroll p-2 mb-2">
        {messages.map((msg, i) => (
          <div key={i}>{msg}</div>
        ))}
      </div>
      <form onSubmit={sendMessage} className="flex gap-2">
        <input
          value={input}
          onChange={(e) => setInput(e.target.value)}
          className="border p-2 flex-1"
          placeholder="Type a message..."
        />
        <button className="bg-blue-500 text-white px-4">Send</button>
      </form>
    </div>
  );
}
