import { fetchUsers } from "@/lib/api/users";
import { UserCard } from "@/components/UserCard";

export const dynamic = "force-dynamic"; // Always fetch fresh data

export default async function UsersPage() {
  let users: Awaited<ReturnType<typeof fetchUsers>> = [];
  let error: string | null = null;

  try {
    users = await fetchUsers();
  } catch (err) {
    error = err instanceof Error ? err.message : "Failed to load users.";
  }

  return (
    <main className="max-w-4xl mx-auto px-4 py-12">
      <h1 className="text-3xl font-bold text-slate-900 mb-8">Users</h1>

      {error && (
        <div className="rounded-lg bg-red-50 border border-red-200 p-4 text-red-700 mb-6">
          {error}
        </div>
      )}

      {users.length === 0 && !error && (
        <p className="text-slate-500">No users found. Create one via the API.</p>
      )}

      <div className="grid gap-4">
        {users.map((user) => (
          <UserCard key={user.id} user={user} />
        ))}
      </div>
    </main>
  );
}
