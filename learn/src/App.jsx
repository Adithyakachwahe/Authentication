import React, { useState } from "react";
import Register from "./component/Register";
import { login, register } from "./services/userService";
import { toast, ToastContainer } from "react-toastify";
import "react-toastify/dist/ReactToastify.css";
import userContext from "./contexts/userContext";
import Login from "./component/Login";

export default function App() {
  const info = {
    email: "",
    password: "",
  };

  const [user, setUser] = useState(info);
  const handleSubmit = (e, type) => {
    e.preventDefault();
    if (type === "reg") {
      console.log(user);
      register(user).then((res) => {
        if (res.data.success) toast.success(res.data.success);
        else toast.error(res.data.error);
      });
    } else if (type === "log") {
      console.log(user);
      login(user).then((res) => {
        if (res.data.success) toast.success(res.data.success);
        else toast.error(res.data.error);
      });
    }
  };
  return (
    <>
      <ToastContainer />
      <userContext.Provider value={{ user, setUser, handleSubmit }}>
        <Register />
        <Login />
      </userContext.Provider>
    </>
  );
}
