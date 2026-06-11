import { apiFetch } from "./client";

export interface User {
  id: string;
  username: string;
  email: string;
  is_active: boolean;
  created_at: string;
  updated_at: string;
}

export interface CreateUserPayload {
  username: string;
  email: string;
  password: string;
}

export async function fetchUsers(limit = 100, offset = 0): Promise<User[]> {
  return apiFetch<User[]>(`/users/?limit=${limit}&offset=${offset}`);
}

export async function fetchUser(id: string): Promise<User> {
  return apiFetch<User>(`/users/${id}`);
}

export async function createUser(payload: CreateUserPayload): Promise<User> {
  return apiFetch<User>("/users/", {
    method: "POST",
    body: JSON.stringify(payload),
  });
}
