import axios from "axios";

const API = axios.create({
  baseURL: "http://127.0.0.1:8000/",
});

export const createMeeting = async (formData) => {
  const response = await API.post("/meeting/create", formData, {
    headers: {
      "Content-Type": "multipart/form-data",
    },
  });
  return response.data;
};
// All meating
export const getMeetings = async () => {
  const response = await API.get("/meetings");
  return response.data;
};
// DELETE meeting
export const deleteMeeting = async (id) => {
  const response = await API.delete(`/meeting/${id}`);
  return response.data;
};
