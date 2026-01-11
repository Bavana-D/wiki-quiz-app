import { useEffect, useState } from "react";

export default function History() {
  const [list, setList] = useState([]);

  useEffect(() => {
    fetch("http://localhost:8000/history")
      .then(res => res.json())
      .then(setList);
  }, []);

  return (
    <table border="1" cellPadding="10">
      <thead>
        <tr>
          <th>Title</th>
          <th>Wikipedia URL</th>
        </tr>
      </thead>
      <tbody>
        {list.map(item => (
          <tr key={item.id}>
            <td>{item.title}</td>
            <td>{item.url}</td>
          </tr>
        ))}
      </tbody>
    </table>
  );
}
