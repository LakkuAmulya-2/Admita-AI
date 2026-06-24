import { cva, type VariantProps } from "class-variance-authority";
import { forwardRef } from "react";
import { cn } from "../../lib/utils";

const buttonVariants = cva(
  "inline-flex items-center justify-center gap-2 rounded-2xl border font-semibold transition-all duration-200 focus-visible:outline-none focus-visible:ring-2 focus-visible:ring-indigo-500/50 focus-visible:ring-offset-2 disabled:pointer-events-none disabled:opacity-50",
  {
    variants: {
      variant: {
        primary:
          "border-transparent bg-gradient-to-r from-indigo-500 via-violet-500 to-indigo-600 text-white shadow-glow hover:scale-[1.02] hover:shadow-glow active:scale-[0.98]",
        secondary:
          "border-indigo-200/60 bg-white/80 text-slate-800 backdrop-blur hover:border-indigo-300 hover:bg-indigo-50/50",
        ghost: "border-transparent bg-transparent text-slate-600 hover:bg-indigo-50/80 hover:text-indigo-700",
        outline:
          "border-2 border-transparent bg-white text-indigo-600 [background:linear-gradient(white,white)_padding-box,linear-gradient(135deg,#6366f1,#8b5cf6,#06b6d4)_border-box] hover:shadow-card",
      },
      size: {
        default: "h-12 px-6 text-sm",
        sm: "h-10 px-4 text-sm",
        lg: "h-14 px-8 text-base",
      },
    },
    defaultVariants: {
      variant: "primary",
      size: "default",
    },
  }
);

export interface ButtonProps
  extends React.ButtonHTMLAttributes<HTMLButtonElement>,
    VariantProps<typeof buttonVariants> {}

export const Button = forwardRef<HTMLButtonElement, ButtonProps>(
  ({ className, variant, size, ...props }, ref) => (
    <button ref={ref} className={cn(buttonVariants({ variant, size, className }))} {...props} />
  )
);

Button.displayName = "Button";
