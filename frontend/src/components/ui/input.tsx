import { forwardRef } from "react";
import { cn } from "../../lib/utils";

interface InputProps extends React.InputHTMLAttributes<HTMLInputElement> {
  label: string;
}

export const Input = forwardRef<HTMLInputElement, InputProps>(({ className, label, ...props }, ref) => (
  <label className="block space-y-2 text-sm font-medium text-slate-700">
    <span>{label}</span>
    <input
      ref={ref}
      className={cn(
        "w-full rounded-2xl border border-slate-200 bg-white/90 px-4 py-3.5 text-slate-900 shadow-sm outline-none transition placeholder:text-slate-400 focus:border-indigo-400 focus:ring-4 focus:ring-indigo-500/10",
        className
      )}
      {...props}
    />
  </label>
));

Input.displayName = "Input";
