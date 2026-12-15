import * as DialogPrimitive from "@radix-ui/react-dialog";
import { AnimatePresence, m, useReducedMotion } from "motion/react";

export const Dialog = DialogPrimitive.Root;
export const DialogTrigger = DialogPrimitive.Trigger;
export const DialogClose = DialogPrimitive.Close;
export const DialogTitle = DialogPrimitive.Title;

type DialogContentProps = React.ComponentPropsWithRef<typeof DialogPrimitive.Content> & {
  open: boolean;
  placement?: "dialog" | "drawer";
};

export function DialogContent({ open, placement = "dialog", className, children, ...props }: DialogContentProps) {
  const reduceMotion = useReducedMotion();
  const drawer = placement === "drawer";
  const ease = [0.22, 1, 0.36, 1] as const;

  return (
    <AnimatePresence>
      {open && (
        <DialogPrimitive.Portal forceMount key={placement}>
          <DialogPrimitive.Overlay asChild>
            <m.div className="dialog-overlay" initial={reduceMotion ? false : { opacity: 0 }}
              animate={{ opacity: 1 }} exit={reduceMotion ? { opacity: 1 } : { opacity: 0, transition: { duration: .18 } }}
              transition={{ duration: reduceMotion ? 0 : .2, ease }} />
          </DialogPrimitive.Overlay>
          <DialogPrimitive.Content asChild {...props}>
            <m.div className={`dialog-content ${className ?? ""}`}
              initial={reduceMotion ? false : { opacity: 0, x: drawer ? 20 : 0, y: drawer ? 0 : 9 }}
              animate={{ opacity: 1, x: 0, y: 0 }}
              exit={reduceMotion ? { opacity: 1 } : {
                opacity: 0, x: drawer ? 12 : 0, y: drawer ? 0 : 5, transition: { duration: .18, ease },
              }}
              transition={{ duration: reduceMotion ? 0 : .3, ease }}>
              {children}
            </m.div>
          </DialogPrimitive.Content>
        </DialogPrimitive.Portal>
      )}
    </AnimatePresence>
  );
}
