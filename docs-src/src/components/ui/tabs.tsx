import * as TabsPrimitive from "@radix-ui/react-tabs";
import { m, useReducedMotion } from "motion/react";

export const Tabs = TabsPrimitive.Root;

export function TabsList(props: React.ComponentPropsWithRef<typeof TabsPrimitive.List>) {
  return <TabsPrimitive.List className="tab-list" {...props} />;
}

export function TabsTrigger({ className, ...props }: React.ComponentPropsWithRef<typeof TabsPrimitive.Trigger>) {
  return <TabsPrimitive.Trigger className={`tab-trigger ${className ?? ""}`} {...props} />;
}

export function TabsContent({ children, ...props }: React.ComponentPropsWithRef<typeof TabsPrimitive.Content>) {
  const reduceMotion = useReducedMotion();
  return (
    <TabsPrimitive.Content className="tab-content" {...props}>
      <m.div initial={reduceMotion ? false : { opacity: .45, y: 4 }} animate={{ opacity: 1, y: 0 }}
        transition={{ duration: reduceMotion ? 0 : .24, ease: [0.22, 1, 0.36, 1] }}>
        {children}
      </m.div>
    </TabsPrimitive.Content>
  );
}
