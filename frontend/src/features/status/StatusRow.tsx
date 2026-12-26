interface StatusRowProps {
  name: string
  ready: boolean
  value: string
}

export function StatusRow({ name, ready, value }: StatusRowProps) {
  return (
    <li className="flex items-center gap-3 px-4 py-3">
      <span
        aria-hidden
        className={`size-2.5 rounded-full ${ready ? 'bg-emerald-500' : 'bg-amber-500'}`}
      />
      <span className="font-medium">{name}</span>
      <span className="ml-auto text-sm text-slate-600">{value}</span>
    </li>
  )
}
