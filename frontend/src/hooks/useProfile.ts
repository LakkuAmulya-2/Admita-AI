"use client";

import { useMutation, useQuery, useQueryClient } from "@tanstack/react-query";
import { updateProfile } from "../services/api/profile";

export function useProfile() {
  return useQuery({
    queryKey: ["profile"],
    queryFn: () => import("../services/api/profile").then((m) => m.fetchProfile()),
  });
}

export function useUpdateProfile() {
  const queryClient = useQueryClient();
  return useMutation({
    mutationFn: updateProfile,
    onSuccess: () => queryClient.invalidateQueries({ queryKey: ["profile"] }),
  });
}
