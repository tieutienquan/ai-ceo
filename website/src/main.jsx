const { useState } = React;

function App() {
  const [count, setCount] = useState(0);
  return (
    <div className="app">
      <h1>Trang web React đơn giản</h1>
      <p>Ví dụ SPA: nút đếm</p>
      <button onClick={() => setCount(c => c + 1)}>Đã bấm {count} lần</button>
    </div>
  );
}

ReactDOM.render(<App />, document.getElementById('root'));
