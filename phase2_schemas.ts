/**
 * Auto-generated Zod schemas for validation
 */
import { z } from 'zod';


// Schemas for /users



export const UsersSchema = z.object({

  id: z.number().int(),

  name: z.string(),

  email: z.string(),

  active: z.boolean(),

});

export type Users = z.infer<typeof UsersSchema>;




// Schemas for /products



export const ProductsSchema = z.object({

  id: z.number().int(),

  title: z.string(),

  price: z.number(),

  stock: z.number().int(),

});

export type Products = z.infer<typeof ProductsSchema>;



