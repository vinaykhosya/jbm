import * as React from "react";
import * as DialogPrimitive from "@radix-ui/react-dialog";
import { cn } from "../../lib/utils";

function Dialog({ open, onOpenChange, children }) {
  return (
    <DialogPrimitive.Root open={open} onOpenChange={onOpenChange}>
      {children}
    </DialogPrimitive.Root>
  );
}

function DialogTrigger({ children }) {
  return <DialogPrimitive.Trigger asChild>{children}</DialogPrimitive.Trigger>;
}

function DialogContent({ children, className, ...props }) {
  return (
    <DialogPrimitive.Portal>
      <DialogPrimitive.Overlay className="fixed inset-0 z-50 bg-black/50 backdrop-blur-sm" />
      <DialogPrimitive.Content
        className={cn(
          "fixed left-[50%] top-[50%] z-50 w-full max-w-md translate-x-[-50%] translate-y-[-50%] rounded-lg bg-white p-6 shadow-lg",
          className
        )}
        {...props}
      >
        {children}
      </DialogPrimitive.Content>
    </DialogPrimitive.Portal>
  );
}

function DialogHeader({ children }) {
  return <div className="mb-4">{children}</div>;
}

function DialogTitle({ children }) {
  return (
    <DialogPrimitive.Title className="text-lg font-semibold leading-none tracking-tight">
      {children}
    </DialogPrimitive.Title>
  );
}

function DialogDescription({ children }) {
  return (
    <DialogPrimitive.Description className="text-sm text-gray-500">
      {children}
    </DialogPrimitive.Description>
  );
}

function DialogClose({ children }) {
  return <DialogPrimitive.Close asChild>{children}</DialogPrimitive.Close>;
}

export {
  Dialog,
  DialogTrigger,
  DialogContent,
  DialogHeader,
  DialogTitle,
  DialogDescription,
  DialogClose,
};
