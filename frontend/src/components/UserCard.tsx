import type { User } from "@/lib/api/users";

interface UserCardProps {
  user: User;
}

export function UserCard({ user }: UserCardProps) {
  const formattedDate = new Date(user.created_at).toLocaleDateString("en-US", {
    year: "numeric",
    month: "short",
    day: "numeric",
  });

  return (
    <div className="rounded-xl border border-slate-200 bg-white p-5 shadow-sm flex items-center justify-between">
      <div>
        <p className="font-semibold text-slate-900">{user.username}</p>
        <p className="text-sm text-slate-500">{user.email}</p>
        <p className="text-xs text-slate-400 mt-1">Joined {formattedDate}</p>
      </div>
      <span
        className={`inline-flex items-center rounded-full px-2.5 py-0.5 text-xs font-medium ${
          user.is_active
            ? "bg-green-100 text-green-700"
            : "bg-slate-100 text-slate-500"
        }`}
      >
        {user.is_active ? "Active" : "Inactive"}
      </span>
    </div>
  );
}
