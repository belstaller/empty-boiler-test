import { apiFetch } from "./client";

export interface Item {
  id: string;
  owner_id: string;
  title: string;
  description: string;
  is_published: boolean;
  created_at: string;
  updated_at: string;
}

export interface CreateItemPayload {
  title: string;
  description?: string;
}

export async function fetchItemsByOwner(ownerId: string): Promise<Item[]> {
  return apiFetch<Item[]>(`/items/?owner_id=${ownerId}`);
}

export async function fetchItem(id: string): Promise<Item> {
  return apiFetch<Item>(`/items/${id}`);
}

export async function createItem(
  ownerId: string,
  payload: CreateItemPayload,
): Promise<Item> {
  return apiFetch<Item>(`/items/?owner_id=${ownerId}`, {
    method: "POST",
    body: JSON.stringify(payload),
  });
}

export async function deleteItem(id: string, requesterId: string): Promise<void> {
  await apiFetch<{ message: string }>(`/items/${id}?requester_id=${requesterId}`, {
    method: "DELETE",
  });
}
