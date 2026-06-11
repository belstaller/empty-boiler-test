import type { Item } from "@/lib/api/items";

interface ItemCardProps {
  item: Item;
  onDelete?: (id: string) => void;
}

export function ItemCard({ item, onDelete }: ItemCardProps) {
  return (
    <div className="rounded-xl border border-slate-200 bg-white p-5 shadow-sm">
      <div className="flex items-start justify-between gap-4">
        <div className="flex-1 min-w-0">
          <h3 className="font-semibold text-slate-900 truncate">{item.title}</h3>
          {item.description && (
            <p className="text-sm text-slate-500 mt-1 line-clamp-2">{item.description}</p>
          )}
        </div>
        <div className="flex items-center gap-2 shrink-0">
          <span
            className={`inline-flex items-center rounded-full px-2.5 py-0.5 text-xs font-medium ${
              item.is_published
                ? "bg-brand-50 text-brand-500"
                : "bg-slate-100 text-slate-500"
            }`}
          >
            {item.is_published ? "Published" : "Draft"}
          </span>
          {onDelete && (
            <button
              onClick={() => onDelete(item.id)}
              className="text-xs text-red-500 hover:text-red-700 transition-colors"
              aria-label={`Delete ${item.title}`}
            >
              Delete
            </button>
          )}
        </div>
      </div>
    </div>
  );
}
