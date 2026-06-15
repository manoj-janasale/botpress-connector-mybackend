import { useState } from "react";

type ResourceFormProps = {
  onSave: (payload: any) => Promise<void>;
};

export default function ResourceForm({
  onSave,
}: ResourceFormProps) {
  const [formData, setFormData] = useState({
    account_name: "",
    resource_name: "",
    webhook_id: "",
    description: "",
  });

  const handleChange = (
    e: React.ChangeEvent<HTMLInputElement>
  ) => {
    setFormData({
      ...formData,
      [e.target.name]: e.target.value,
    });
  };

  const handleSubmit = async (
    e: React.FormEvent
  ) => {
    e.preventDefault();

    await onSave(formData);

    setFormData({
      account_name: "",
      resource_name: "",
      webhook_id: "",
      description: "",
    });
  };

  return (
    <form
      onSubmit={handleSubmit}
      style={{
        display: "flex",
        flexDirection: "column",
        gap: "12px",
        marginBottom: "30px",
      }}
    >
      <input
        name="account_name"
        placeholder="Account Name"
        value={formData.account_name}
        onChange={handleChange}
        required
      />

      <input
        name="resource_name"
        placeholder="Resource Name"
        value={formData.resource_name}
        onChange={handleChange}
        required
      />

      <input
        name="webhook_id"
        placeholder="Botpress Webhook ID"
        value={formData.webhook_id}
        onChange={handleChange}
        required
      />

      <input
        name="description"
        placeholder="Description"
        value={formData.description}
        onChange={handleChange}
      />

      <button type="submit">
        Save Resource
      </button>
    </form>
  );
}